import { useEffect, useState } from 'react'
import { useAuth } from '../../contexts/AuthContext'
import { getP4ProgramCard } from '../../services/catalogueService'
import { getSessionRecommendations } from '../../services/recommendationService'
import { getSessions } from '../../services/sessionService'
import type { P4ProgramCard } from '../../types/catalogue'
import type { Session } from '../../types/questionnaire'
import { englishProgram, englishCatalogueText } from '../../utils/catalogueEnglish'
import { formatCodeLabel, formatDuration } from '../../utils/formatters'
import { choiceLabel } from '../../utils/questionnaireFields'
import { EmptyCard, LoadingCard, StatusBanner } from '../common/StateFeedback'
import './selectedPathways.css'

type Step = { title: string; detail?: string }
type Route = { steps: Step[]; matchesGoal: boolean; careers: string[] }

export function buildAcademicRoute(card: P4ProgramCard, goal: string): Route {
    const title = englishProgram(card.program_id, card.name)
    const text = (card.name + ' ' + (card.degree_type ?? '')).toLowerCase()
    const institution = card.institution.name
    const duration = formatDuration(card.duration_months)
    const computingGoal = ['analyste_donnees', 'developpeur_logiciel', 'ingenieur_informatique', 'analyste_cybersecurite', 'administrateur_reseaux'].includes(goal)
    const computingRoute = card.interests.some(tag => ['informatique', 'data_ia'].includes(tag))
    const matchesGoal = !!goal && (card.career_paths.includes(goal) || (computingGoal && computingRoute))
    const steps: Step[] = []
    const add = (title: string, detail?: string) => steps.push({ title, detail })

    if (card.program_id.startsWith('P-CPGE-') || /\bcpge\b|mpsi/.test(text)) {
        add('Preparatory classes (MPSI → MP)', institution + ' · 2 years')
        add('Engineering school entrance competition', 'Competitive selection, e.g. CNC')
        add('Engineering studies', 'Typically 3 additional years; select a relevant specialization')
        add('Engineering diploma')
    } else if (card.name.includes('→') && /preparatory|préparatoire/.test(text)) {
        add('Integrated preparatory cycle', institution + ' · 2 years')
        add('Engineering cycle', card.name.split('→').slice(1).join('→').trim() + ' · 3 years; specialization subject to allocation')
        add('Engineering diploma', '5 years in total')
    } else if (/doctor of medicine|doctor of pharmacy|doctor of dental medicine/.test(text)) {
        add('Competitive admission', institution)
        add(title, duration)
        add('Professional qualification', 'Complete examinations, clinical training and applicable practice requirements')
    } else if (/encg/.test(text)) {
        add('TAFEM entrance competition', institution)
        add('Commerce and management studies', 'Common core followed by specialization')
        add('ENCG diploma', duration)
    } else if (/\bdut\b/.test(text)) {
        add(title, institution + ' · ' + duration)
        add('Further studies (optional)', 'Licence or engineering-school admission, subject to selection')
    } else if (/licence|bachelor/.test(text) || card.duration_months === 36) {
        const parts = card.name.split('→')
        if (parts.length > 1) {
            add(englishCatalogueText(parts[0].trim()), institution)
            add(englishCatalogueText(parts.slice(1).join('→').trim()), 'Later specialization; confirm entry requirements')
        } else {
            add(title, institution)
        }
        add('Licence / Bachelor degree', duration)
        if (matchesGoal && goal === 'chercheur_scientifique') {
            add('Relevant Master', 'Admission subject to selection')
            add('Doctorate', 'Research training; admission subject to selection')
        } else if (matchesGoal && (goal === 'ingenieur_informatique' || goal === 'ingenieur_industriel')) {
            add('Engineering-school admission', 'Competitive or selective progression; verify eligible entry level')
            add('Engineering diploma', 'Complete the required engineering cycle')
        } else {
            add('Further specialization (optional)', 'Relevant Master, internship or professional training')
        }
    } else {
        add(title, institution + ' · ' + duration)
        add(englishCatalogueText(card.degree_type ?? 'Complete the programme'), 'Confirm the exact academic progression with the institution')
    }

    return { steps, matchesGoal, careers: card.career_paths }
}

type Props = {
    selectedIds: string[]
    preferredSessionId: number | null
    onGoToRecommendations: () => void
    onOpenProgram: (id: string) => void
}

export default function SelectedPathwaysPage({ selectedIds, preferredSessionId, onGoToRecommendations, onOpenProgram }: Props) {
    const { token } = useAuth()
    const [session, setSession] = useState<Session | null>(null)
    const [cards, setCards] = useState<P4ProgramCard[]>([])
    const [loading, setLoading] = useState(true)
    const [error, setError] = useState<string | null>(null)

    useEffect(() => {
        const controller = new AbortController()
        setCards([])
        setSession(null)
        setError(null)
        if (!token || !selectedIds.length) {
            setLoading(false)
            return () => controller.abort()
        }
        setLoading(true)
        async function load() {
            try {
                const sessions = await getSessions(token!, 0, 50, controller.signal)
                const completed = sessions.filter(s => s.status === 'completed' && s.profile_confirmed)
                const current = completed.find(s => s.id === preferredSessionId) ?? completed[completed.length - 1]
                if (!current || controller.signal.aborted) return
                const recs = await getSessionRecommendations(current.id, token!, 2000, controller.signal)
                const allowed = new Set([...recs.recommendations, ...recs.location_to_verify].map(r => r.program_id))
                const results = await Promise.all(selectedIds.filter(id => allowed.has(id)).map(id => getP4ProgramCard(id, controller.signal)))
                if (!controller.signal.aborted) {
                    setSession(current)
                    setCards(results)
                }
            } catch (err) {
                if (!controller.signal.aborted) setError(err instanceof Error ? err.message : 'Unable to load your pathways.')
            } finally {
                if (!controller.signal.aborted) setLoading(false)
            }
        }
        void load()
        return () => controller.abort()
    }, [token, selectedIds, preferredSessionId])

    const goal = String(session?.profile?.code_metier ?? '')
    const bac = String(session?.profile?.bac ?? session?.profile?.code_bac ?? '')
    const routes = cards.filter(card => selectedIds.includes(card.program_id)).map(card => ({ card, route: buildAcademicRoute(card, goal) }))
    return (
        <section className="panel selected-pathways">
            <div className="panel-heading">
                <div>
                    <h2>Academic Pathways</h2>
                    <p>Explore the academic progression of your selected recommendations, from Baccalaureate to your career goal.</p>
                </div>
                <button type="button" className="btn-secondary btn-sm" onClick={onGoToRecommendations}>Back to recommendations</button>
            </div>
            {error && <StatusBanner tone="error" message={error} />}
            {loading ? <LoadingCard label="Building your academic pathways..." /> : !routes.length ? (
                <EmptyCard title="No recommendations selected" description="Open a recommendation and choose Add to comparison to include it in your academic pathways." />
            ) : (
                <>
                    <div className="pathway-flow">
                        <div className="pathway-node pathway-root"><strong>Baccalaureate</strong>{bac && <small>{formatCodeLabel(bac)}</small>}</div>
                        <div className="pathway-arrow" aria-hidden="true">↓</div>
                        <div className="pathway-branches" style={{ '--branch-count': routes.length } as React.CSSProperties}>
                            {routes.map(({ card, route }) => (
                                <article className="pathway-branch" key={card.program_id}>
                                    <div className="pathway-branch-heading">
                                        <strong>{card.institution.name}</strong>
                                        <small>{englishProgram(card.program_id, card.name)}</small>
                                    </div>
                                    {route.steps.map((step, index) => (
                                        <div className="pathway-step" key={index}>
                                            <div className="pathway-arrow" aria-hidden="true">↓</div>
                                            <div className="pathway-node"><strong>{step.title}</strong>{step.detail && <small>{step.detail}</small>}</div>
                                        </div>
                                    ))}
                                    <div className="pathway-arrow" aria-hidden="true">↓</div>
                                    {route.matchesGoal ? (
                                        <div className="pathway-node pathway-goal"><strong>{choiceLabel(goal)}</strong><small>Potential career outcome; verify required qualifications</small></div>
                                    ) : (
                                        <div className="pathway-node pathway-unconfirmed"><strong>{route.careers.length ? route.careers.map(choiceLabel).join(' / ') : 'Career options to verify'}</strong><small>{goal ? 'No direct pathway to the selected career is confirmed.' : 'No career goal specified.'}</small></div>
                                    )}
                                    <button type="button" className="btn-secondary btn-sm" onClick={() => onOpenProgram(card.program_id)}>Inspect official sources</button>
                                </article>
                            ))}
                        </div>
                        {goal && <div className="pathway-target"><strong>Your career goal: {choiceLabel(goal)}</strong><small>Each branch shows a possible progression. Admission, further studies and employment are not guaranteed.</small></div>}
                    </div>
                </>
            )}
        </section>
    )
}
