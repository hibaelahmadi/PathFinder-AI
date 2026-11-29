"""Local hybrid retrieval: TF-IDF + latent semantic vectors (LSA), no API key."""
import asyncio,json,re,unicodedata
from functools import lru_cache
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parents[2]
STOP=set('le la les de du des un une et en au aux pour sur a est dans avec par ou quelle quelles quels quel comment je tu il elle nous vous ce cette ces se son sa ses que qui the of and in to for is as'.split())
ALIASES={'aui':'al akhawayn','isic':'information communication','ensa':'sciences appliquees','encg':'commerce gestion','emsi':'marocaine ingenieur','ia':'intelligence artificielle','ai':'intelligence artificielle','code':'programmation informatique','coding':'informatique','dev':'developpement logiciel','software':'logiciel informatique','doctor':'medecine','nurse':'infirmier','business':'management gestion','computer':'informatique','data':'donnees statistiques','sma':'mathematiques','svt':'biologie'}
def tokens(s):
 s=unicodedata.normalize('NFKD',s.lower()).encode('ascii','ignore').decode()
 a=[x for x in re.findall(r'[a-z0-9]+',s) if len(x)>1 and x not in STOP]
 return a

def read_chunks(root=ROOT):return [json.loads(l) for l in (root/'documents/chunks.jsonl').read_text(encoding='utf8').splitlines() if l.strip()]

def build_index(root=ROOT):
 from sklearn.feature_extraction.text import TfidfVectorizer
 from sklearn.decomposition import TruncatedSVD
 from scipy.sparse import save_npz
 rows=read_chunks(root);v=TfidfVectorizer(tokenizer=tokens,token_pattern=None,lowercase=False,sublinear_tf=True,dtype=np.float64)
 X=v.fit_transform([r['text'] for r in rows]);k=min(128,X.shape[0]-1,X.shape[1]-1)
 svd=TruncatedSVD(n_components=k,random_state=42);E=svd.fit_transform(X);E/=np.maximum(np.linalg.norm(E,axis=1,keepdims=True),1e-12)
 out=root/'index';out.mkdir(exist_ok=True);save_npz(out/'tfidf.npz',X)
 np.savez_compressed(out/'lsa.npz',components=svd.components_,embeddings=E,idf=v.idf_)
 (out/'vocabulary.json').write_text(json.dumps(v.vocabulary_,ensure_ascii=False),encoding='utf8')
 import hashlib
 digest=hashlib.sha256((root/'documents/chunks.jsonl').read_bytes()).hexdigest()
 (out/'model.json').write_text(json.dumps(dict(algorithm='TF-IDF + TruncatedSVD/LSA',dimensions=k,random_state=42,corpus_sha256=digest,neural_embeddings=False,documents=len(rows))),encoding='utf8')
 _index.cache_clear()
 return {'documents':len(rows),'dimensions':k}

@lru_cache(maxsize=1)
def _index():
 from scipy.sparse import load_npz
 import hashlib
 m=json.loads((ROOT/'index/model.json').read_text());digest=hashlib.sha256((ROOT/'documents/chunks.jsonl').read_bytes()).hexdigest()
 if m['corpus_sha256']!=digest:raise ValueError('Index périmé : exécuter python -m pathfinder_p4.cli build-index')
 return read_chunks(),json.loads((ROOT/'index/vocabulary.json').read_text()),load_npz(ROOT/'index/tfidf.npz'),dict(np.load(ROOT/'index/lsa.npz',allow_pickle=False))

FILTERS={'institution_id','program_id','city','sector','field','academic_year','direct_post_bac','exploration_visible','source_id'}

# The fixed documentary index is retained. Search current catalogue records
# separately so additions and admission updates are immediately searchable.
def catalogue_evidence(query, filters, top_k):
 from .catalog import load
 from collections import Counter
 import math
 institutions={i['institution_id']:i for i in load('institutions')}
 sources={s['source_id']:s for s in load('sources')}
 sources.update({key:dict(source_id=key,**value) for key,value in load('admission_updates')['sources'].items()})
 synonyms={'admission':'acces concours selection preselection','requirements':'conditions','medicine':'medecine','engineering':'ingenierie ingenieur','law':'droit juridique','economics':'economie','management':'gestion','science':'sciences','tuition':'frais scolarite','degree':'diplome','university':'universite','preparatory':'preparatoire','pharmacy':'pharmacie','cutoff':'seuil','threshold':'seuil','health':'sante','artificial':'artificielle','intelligence':'intelligence','literature':'lettres','computer':'informatique','informatics':'informatique','english':'anglais','french':'francais'}
 original_terms=set(tokens(query))
 query_terms=set(original_terms)
 for term in list(query_terms):
  query_terms.update(tokens(ALIASES.get(term,'')+' '+synonyms.get(term,'')))
 if not query_terms:return []
 candidates=[]
 for p in load('programs_exploration'):
  i=institutions[p['institution_id']]
  source=sources.get(p['source_id'],{})
  supporting=[sources[k] for k in p.get('source_ids',[]) if k in sources]
  title=p['name']
  text=f"{i['name']} ({i.get('city') or 'City to confirm'}). Programme: {title}."
  if p.get('degree_type'):text+=f" Degree: {p['degree_type']}."
  if p.get('duration_months'):text+=f" Duration: {p['duration_months']} months."
  if p.get('accepted_bac_types'):text+=" Accepted Bac streams: "+', '.join(p['accepted_bac_types'])+"."
  if p.get('annual_cost') is not None:text+=f" Annual tuition: {p['annual_cost']} MAD."
  elif p.get('annual_tuition_range'):text+=" Published annual tuition range: "+'–'.join(map(str,p['annual_tuition_range']))+" MAD."
  if p.get('admission_details'):text+=' '+p['admission_details']
  elif p.get('notes'):text+=' '+p['notes']
  elif p.get('description'):text+=' '+p['description']
  if p.get('preselection_minimum') is not None:text+=f" Reference preselection threshold: {p['preselection_minimum']}/20."
  if p.get('preselection_minimum_by_bac'):text+=" Reference thresholds by Bac: "+', '.join(f"{k}: {v}/20" for k,v in p['preselection_minimum_by_bac'].items())+"."
  if p.get('admission_formula')=='national75_regional25':text+=" Preselection formula: 75% national exam and 25% regional exam."
  row=dict(chunk_id='CAT-'+p['program_id'],text=text,content_kind='catalogue_summary',
   institution_id=p['institution_id'],program_id=p['program_id'],source_id=p['source_id'],
   document_title=title,publisher=source.get('publisher'),official_url=source.get('url'),
   page_or_section=p.get('source_locator'),academic_year=p.get('academic_year'),checked_at=p.get('checked_at'),
   verification_date=None,verification_status=p.get('status'),city=p.get('verified_city') or i.get('city'),
   sector=i.get('sector'),field=p.get('field'),direct_post_bac=p.get('direct_post_bac'),
   exploration_visible=p.get('exploration_visible'),admission_verified=False,
   supporting_sources=[dict(title=s.get('title'),url=s.get('url'),publisher=s.get('publisher')) for s in supporting if s.get('url')])
  def matches(k,value):
   values=value if isinstance(value,list) else [value]
   actual=row.get(k)
   if k=='field':return any(v in p.get('interests',[]) or v==actual for v in values)
   if k=='source_id':return any(v==actual or any(s.get('source_id')==v for s in supporting) for v in values)
   if k=='city':return any(tokens(str(v))==tokens(str(actual)) for v in values)
   return actual in values
  if not all(matches(k,val) for k,val in filters.items()):continue
  heading=set(tokens(title+' '+i['name']+' '+str(i.get('acronym') or '')+' '+str(row['city'])+' '+ ' '.join(p.get('interests') or [])))
  body=set(tokens(text+' '+ ' '.join(str(s.get('title','')) for s in supporting)))
  location_words=set(tokens(str(row['city'])))
  generic=set('admission admissions requirements requirement conditions condition access acces concours selection preselection cutoff threshold seuil fees tuition frais cost price prix university universite faculty faculte school ecole programme program programs programmes degree diplome study studies information formation formations what which how can apply application year years 2026 2027'.split())
  anchors=original_terms-location_words-generic
  # A matching city alone is not a relevant answer to a question about a
  # particular institution or discipline.
  def anchor_matches(term):
   if term in heading:return True
   if term in {'ensa','encg','emsi','isic','aui'}:
    alias=set(tokens(ALIASES.get(term,'')))
    return bool(alias) and alias<=heading
   return bool(set(tokens(ALIASES.get(term,'')+' '+synonyms.get(term,''))) & heading)
  if anchors and not any(anchor_matches(term) for term in anchors):continue
  hit=query_terms & (body|heading)
  strong=query_terms & heading
  if not hit:continue
  # Reward campus/programme terms above generic admission vocabulary.
  score=(.7*len(strong)+.3*len(hit))/max(1,len(query_terms))
  if score<.06:continue
  row.update(retrieval_score=round(min(1,score),6),retrieval_method='catalogue_keyword_match')
  candidates.append(row)
 return sorted(candidates,key=lambda row:row['retrieval_score'],reverse=True)[:top_k]

def search_evidence(query,filters=None,top_k=5):
 if not isinstance(query,str) or not query.strip():return []
 if not isinstance(top_k,int) or isinstance(top_k,bool) or not 1<=top_k<=50:raise ValueError('top_k doit être entre 1 et 50')
 filters=filters or {}
 if set(filters)-FILTERS:raise ValueError('Filtre inconnu: '+','.join(sorted(set(filters)-FILTERS)))
 current=catalogue_evidence(query,filters,top_k)
 rows,vocab,X,m=_index();terms=tokens(query)
 for t in list(terms):terms.extend(tokens(ALIASES.get(t,'')))
 from collections import Counter
 from scipy.sparse import csr_matrix
 c=Counter(t for t in terms if t in vocab)
 if not c:return current
 q=np.zeros(len(vocab))
 for t,n in c.items():q[vocab[t]]=(1+np.log(n))*m['idf'][vocab[t]]
 q/=max(np.linalg.norm(q),1e-12);lex=np.asarray(X@q).ravel();z=q@m['components'].T;z/=max(np.linalg.norm(z),1e-12);sem=m['embeddings']@z;score=.7*lex+.3*np.maximum(sem,0)
 result=[]
 named_acronyms=set(tokens(query)) & {'ensa','encg','emsi','isic','aui','cpge','ensam','fst','est'}
 for idx in np.argsort(-score):
  if lex[idx]<0.035 or score[idx]<0.05:continue
  r=rows[idx]
  if named_acronyms:
   document_terms=set(tokens(r.get('text','')+' '+str(r.get('document_title') or '')))
   if not any(t in document_terms or (set(tokens(ALIASES.get(t,''))) and set(tokens(ALIASES[t]))<=document_terms) for t in named_acronyms):continue
  if any((r.get(k) not in val if isinstance(val,list) else r.get(k)!=val) for k,val in filters.items()):continue
  result.append(dict(r,retrieval_score=round(float(score[idx]),6),retrieval_method='tfidf_lsa_hybrid',admission_verified=False))
  if len(result)>=top_k:break
 # Prefer the updated programme summary over its older indexed copy, but
 # retain original documentary passages for distinct programmes/sources.
 current_ids={r['program_id'] for r in current}
 combined=current+[r for r in result if r.get('program_id') not in current_ids]
 return sorted(combined,key=lambda r:r['retrieval_score'],reverse=True)[:top_k]

async def retrieve_evidence(query,filters=None,top_k=5):
 return await asyncio.to_thread(search_evidence,query,filters,top_k)
