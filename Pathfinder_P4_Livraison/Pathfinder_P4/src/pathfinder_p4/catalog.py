import json
from .retrieval import ROOT
from . import public_routes

# Correct missing or misleading subject labels in the existing catalogue.
INTEREST_FIXES = {
 'P-1b5e8b678bb35c': ['ingenierie'],
 'P-7da4d82a0d24c7': ['commerce_gestion', 'arts_design'],
 'P-5c987e98bdaa19': ['sante'],
 'P-f3862052f5b28c': ['commerce_gestion', 'economie_finance'],
 'P-34ce387ece8e81': ['agriculture', 'biologie', 'environnement'],
 'P-f9bab4bb8d054e': ['commerce_gestion', 'economie_finance'],
 'P-8a584761b2e116': ['environnement', 'physique'],
 'P-0637a79f04ef69': ['commerce_gestion', 'sciences_humaines'],
 'P-3c27bae62107f0': ['informatique', 'ingenierie'],
 'P-6cfa325605182c': ['sciences_humaines', 'lettres_langues'],
}

def correct_interests(row):
 if row['program_id'] in INTEREST_FIXES:
  interests = INTEREST_FIXES[row['program_id']]
  return dict(row, interests=interests, field=interests[0])
 if row['program_id'] in ('P-526a58671d44b9', 'P-8ef9b09b0a33e9'):
  # The engineering cycle itself is not accessible immediately after Bac.
  return dict(row, name='Preparatory cycle pathway to Biomedical Engineering',
              duration_months=60, degree_type='Engineering pathway',
              notes=row.get('notes', '') + ' The engineering cycle requires Bac+2; apply to the preparatory cycle first.')
 return row

def load(name):
 rows = json.loads((ROOT/'data'/f'{name}.json').read_text(encoding='utf8'))
 if name in ('programs', 'programs_exploration'):
  updates = load('admission_updates')
  by_id = {
   pid: {key: value for key, value in group.items() if key != 'program_ids'}
   for group in updates['groups'] for pid in group['program_ids']
  }
  routes, _ = public_routes.records()
  route_ids = {row['program_id'] for row in routes}
  return [correct_interests(dict(row, **by_id.get(row['program_id'], {}))) for row in rows if row['program_id'] not in route_ids] + routes
 if name == 'institutions':
  renamed = {
   'PUB049': 'Faculté des Sciences Juridiques et Politiques Marrakech',
   'PUB036': 'Faculté des Sciences Juridiques et Politiques Fès',
   'PUB050': 'Faculté d’Économie et de Gestion El Kelâa des Sraghna',
   'PUB088': 'Faculté des Sciences Juridiques et Politiques Tanger',
   'PUB089': 'Faculté des Sciences Juridiques et Politiques Tétouan',
  }
  return [
   dict(row, city='Safi', city_status='registre') if row['institution_id']=='PUB057'
   else dict(row, name=renamed[row['institution_id']]) if row['institution_id'] in renamed
   else row for row in rows
  ] + public_routes.institutions()
 if name == 'sources':
  return rows + public_routes.records()[1]
 return rows
def programs(city=None,sector=None,field=None,direct_post_bac=None,include_archive=False):
 institutions={i['institution_id']:i for i in load('institutions')};result=[]
 for p in load('programs'):
  if not include_archive and not p['exploration_visible']:continue
  i=institutions[p['institution_id']]
  if city is not None and i['city']!=city:continue
  if sector is not None and i['sector']!=sector:continue
  if field is not None and field not in p['interests']:continue
  if direct_post_bac is not None and p['direct_post_bac'] is not direct_post_bac:continue
  result.append(p)
 return result

def card(program_id):
 p=next((p for p in load('programs') if p['program_id']==program_id),None)
 if p is None:raise KeyError(program_id)
 i=next(i for i in load('institutions') if i['institution_id']==p['institution_id']);s=next(s for s in load('sources') if s['source_id']==p['source_id'])
 updates = load('admission_updates')['sources']
 sources = {source['source_id']: source for source in load('sources')}
 additional_sources = [
  sources[key] if key in sources else dict(source_id=key, checked_at='2026-11-28', **updates[key])
  for key in p.get('source_ids', [])
 ]
 return dict(p,institution=i,sources=[s, *additional_sources],compatibility_score=None,score_type='compatibility_not_admission_probability',eligibility='a_verifier',cost_label='Frais non renseignés' if p['annual_cost'] is None else str(p['annual_cost'])+' MAD/an',warnings=['Conditions de campagne non confirmées','Pistes métiers et intérêts éditoriaux à valider']+(['Campus à confirmer'] if i['city_status']=='rattachement_a_confirmer' or i['entity_type'].startswith('reseau') else []))

def compare(ids):
 if not 1<=len(ids)<=10:raise ValueError('1 à 10 formations')
 return [card(i) for i in dict.fromkeys(ids)]
