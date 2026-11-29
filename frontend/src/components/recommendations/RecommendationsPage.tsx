import { useEffect, useState } from 'react'
import { englishProgram } from '../../utils/catalogueEnglish'
import { choiceLabel } from '../../utils/questionnaireFields'
import { useAuth } from '../../contexts/AuthContext'
import { ApiError } from '../../services/http'
import { getSessionRecommendations } from '../../services/recommendationService'
import { getSessions } from '../../services/sessionService'
import type { Session } from '../../types/questionnaire'
import type {
    RecommendationRead,
    SessionRecommendations,
} from '../../types/recommendation'
import {
    EmptyCard,
    LoadingCard,
    StatusBanner,
} from '../common/StateFeedback'

type RecommendationsPageProps = {
    preferredSessionId: number | null
    selectedIds: string[]
    onSelectSession: (sessionId: number) => void
    onOpenProgram: (programId: string) => void
    onGoToQuestionnaire: () => void
}

function RecommendationCard({
    item,
    onOpenProgram,
    selected = false,
}: {
    item: RecommendationRead
    onOpenProgram: (programId: string) => void
    selected?: boolean
}) {
    return (
        <article className={selected ? 'rec-card rec-card-selected' : 'rec-card'}>
            <div className="rec-card-header">
                <div>
                    <h3>
                        {item.institution_name ?? 'Institution name not specified'}
                    </h3>
                    <p className="muted-text">{englishProgram(item.program_id, item.program)}</p>
                    {selected && <span className="shortlist-mark">✓ Added to comparison</span>}
                </div>

                <div className="rec-score-box">
                    <span className="score-label">Compatibility</span>
                    <strong>
                        {item.score !== null ? `${item.score.toFixed(2)}%` : 'Missing score'}
                    </strong>
                </div>
            </div>

            {item.explanations.length > 0 && (
                <div className="rec-section">
                    <h4>Why this matches your profile</h4>
                    <ul>
                        {item.explanations.map((line, idx) => (
                            <li key={`${item.program_id}-exp-${idx}`}>{line.replace(/: (.+)\.$/, (_, codes: string) => `: ${choiceLabel(codes)}.`)}</li>
                        ))}
                    </ul>
                </div>
            )}

            <div className="rec-actions">
                <button
                    type="button"
                    className="btn-primary btn-sm"
                    onClick={() => onOpenProgram(item.program_id)}
                >
                    Inspect card &amp; official source
                </button>
            </div>
        </article>
    )
}

export function RecommendationsPage({
    preferredSessionId,
    selectedIds,
    onSelectSession,
    onOpenProgram,
    onGoToQuestionnaire,
}: RecommendationsPageProps) {
    const { token } = useAuth()

    const [sessions, setSessions] = useState<Session[]>([])
    const [selectedSessionId, setSelectedSessionId] = useState<number | null>(
        preferredSessionId,
    )
    const [topN, setTopN] = useState(2000)
    const [data, setData] = useState<SessionRecommendations | null>(null)
    const [isLoadingSessions, setIsLoadingSessions] = useState(true)
    const [isLoadingRecs, setIsLoadingRecs] = useState(false)
    const [error, setError] = useState<string | null>(null)

    useEffect(() => {
        if (!token) {
            return
        }
        const controller = new AbortController()

        getSessions(token, 0, 50, controller.signal)
            .then((list) => {
                if (controller.signal.aborted) {
                    return
                }
                setError(null)
                setSessions(list)

                const confirmed = list.filter(
                    (item) => item.status === 'completed' && item.profile_confirmed,
                )
                if (
                    preferredSessionId &&
                    confirmed.some((item) => item.id === preferredSessionId)
                ) {
                    setSelectedSessionId(preferredSessionId)
                } else if (confirmed.length > 0) {
                    setSelectedSessionId(confirmed[confirmed.length - 1].id)
                } else if (list.length > 0) {
                    setSelectedSessionId(list[list.length - 1].id)
                } else {
                    setSelectedSessionId(null)
                }
            })
            .catch((err) => {
                if (err instanceof DOMException && err.name === 'AbortError') {
                    return
                }
                setError(
                    err instanceof ApiError
                        ? err.message
                        : 'Unable to load questionnaire sessions.',
                )
            })
            .finally(() => {
                if (!controller.signal.aborted) {
                    setIsLoadingSessions(false)
                }
            })

        return () => controller.abort()
    }, [token, preferredSessionId])

    useEffect(() => {
        if (!token || selectedSessionId === null) {
            return
        }

        const controller = new AbortController()

        getSessionRecommendations(selectedSessionId, token, topN, controller.signal)
            .then((result) => {
                if (!controller.signal.aborted) {
                    setError(null)
                    setData(result)
                }
            })
            .catch((err) => {
                if (err instanceof DOMException && err.name === 'AbortError') {
                    return
                }
                setData(null)
                setError(
                    err instanceof ApiError
                        ? err.message
                        : 'Unable to load recommendations.',
                )
            })
            .finally(() => {
                if (!controller.signal.aborted) {
                    setIsLoadingRecs(false)
                }
            })

        return () => controller.abort()
    }, [token, selectedSessionId, topN])

    const visibleData = data?.session_id === selectedSessionId ? data : null

    return (
        <div className="workspace-stack">
            <section className="panel">
                <div className="panel-heading">
                    <div>
                        <h2>Academic Recommendations</h2>
                        <p>
                            Ranked exploration matches computed from your confirmed questionnaire
                            profile and the P4 exploration catalogue.
                        </p>
                    </div>
                    {sessions.length > 0 && (
                        <div className="controls-row">
                            <label className="inline-control">
                                <span>Session</span>
                                <select
                                    value={selectedSessionId ?? ''}
                                    onChange={(event) => {
                                        const id = Number(event.target.value)
                                        setSelectedSessionId(id)
                                        onSelectSession(id)
                                    }}
                                >
                                    {sessions.map((session) => (
                                        <option key={session.id} value={session.id}>
                                            Session #{session.id} (
                                            {session.profile_confirmed ? 'Confirmed' : 'Unconfirmed'})
                                        </option>
                                    ))}
                                </select>
                            </label>
                            <label className="inline-control">
                                <span>Results</span>
                                <select
                                    value={topN}
                                    onChange={(event) => setTopN(Number(event.target.value))}
                                >
                                    {[2000, 5, 10, 20, 50, 100].map((val) => (
                                        <option key={val} value={val}>
                                            {val === 2000 ? 'All matches' : `Top ${val}`}
                                        </option>
                                    ))}
                                </select>
                            </label>
                        </div>
                    )}
                </div>

                <StatusBanner
                    tone="warning"
                    title="Important orientation notice"
                    message="A compatibility score reflects alignment with your declared preferences and known criteria — it is NOT an admission probability. Always verify active admission requirements on the official source."
                />
                <p className="shortlist-summary"><strong>{selectedIds.length} of 4 programmes selected.</strong> Open a recommendation and choose Add to comparison to build your shortlist.</p>

                {error && <StatusBanner tone="error" message={error} />}

                {isLoadingSessions || isLoadingRecs ? (
                    <LoadingCard label="Computing recommendations from backend..." />
                ) : sessions.length === 0 ? (
                    <EmptyCard
                        title="No questionnaire sessions found"
                        description="Complete and confirm an orientation questionnaire session first to receive personalized recommendations."
                        action={
                            <button
                                type="button"
                                className="btn-primary"
                                onClick={onGoToQuestionnaire}
                            >
                                Start questionnaire
                            </button>
                        }
                    />
                ) : !visibleData ? (
                    <EmptyCard
                        title="Session not ready for recommendations"
                        description="Confirm your questionnaire session first (or reopen and fix any invalid saved profile fields)."
                        action={
                            <button
                                type="button"
                                className="btn-primary"
                                onClick={onGoToQuestionnaire}
                            >
                                Open questionnaire
                            </button>
                        }
                    />
                ) : (
                    <div className="workspace-stack">
                        <div>
                            <h3 className="section-subtitle">
                                Recommendations and application pathways ({visibleData.recommendations.length} shown of{' '}
                                {visibleData.recommendations_total})
                            </h3>
                            {visibleData.recommendations.length === 0 ? (
                                <EmptyCard
                                    title="No matching programmes found"
                                    description="No available catalogue programme matches your selected fields, Bac stream, grades, cities, sector and budget. Review your choices or check whether the catalogue covers your desired programme."
                                />
                            ) : (
                                <div className="cards-grid">
                                    {visibleData.recommendations.filter(item => item.constraints.eligibility === 'eligible').map((item) => (
                                        <RecommendationCard
                                            key={item.program_id}
                                            item={item}
                                            selected={selectedIds.includes(item.program_id)}
                                            onOpenProgram={onOpenProgram}
                                        />
                                    ))}
                                </div>
                            )}
                            {visibleData.recommendations.some(item => item.constraints.eligibility === 'unknown') && (
                                <div>
                                    <h3 className="section-subtitle">Application pathways — admission to confirm</h3>
                                    <p className="muted-text">These are potential matches, not confirmed admissions. Check the missing entry requirements, selection thresholds, tuition and availability listed on each card.</p>
                                    <div className="cards-grid">
                                        {visibleData.recommendations.filter(item => item.constraints.eligibility === 'unknown').map(item => (
                                            <RecommendationCard key={item.program_id} item={item} selected={selectedIds.includes(item.program_id)} onOpenProgram={onOpenProgram} />
                                        ))}
                                    </div>
                                </div>
                            )}
                        </div>

                        {visibleData.location_to_verify_total > 0 && (
                            <div>
                                <h3 className="section-subtitle">
                                    Programs with Location to Verify ({visibleData.location_to_verify.length}{' '}
                                    shown of {visibleData.location_to_verify_total})
                                </h3>
                                <p className="muted-text">
                                    Because relocation was declined, programs without a confirmed
                                    campus city are listed separately here for verification.
                                </p>
                                <div className="cards-grid">
                                    {visibleData.location_to_verify.map((item) => (
                                        <RecommendationCard
                                            key={item.program_id}
                                            item={item}
                                            onOpenProgram={onOpenProgram}
                                        />
                                    ))}
                                </div>
                            </div>
                        )}
                    </div>
                )}
            </section>
        </div>
    )
}

export default RecommendationsPage
