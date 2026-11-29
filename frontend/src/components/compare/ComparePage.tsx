import { useEffect, useState } from 'react'
import { useAuth } from '../../contexts/AuthContext'
import { getP4ProgramCard } from '../../services/catalogueService'
import { ApiError } from '../../services/http'
import { getSessionRecommendations } from '../../services/recommendationService'
import { getSessions } from '../../services/sessionService'
import type { P4ProgramCard } from '../../types/catalogue'
import type { RecommendationRead } from '../../types/recommendation'
import { formatCodeLabel, formatDuration, formatMad } from '../../utils/formatters'
import {
    EmptyCard,
    LoadingCard,
    StatusBanner,
    VerificationBadge,
} from '../common/StateFeedback'

type ComparePageProps = {
    selectedIds: string[]
    preferredSessionId: number | null
    onGoToRecommendations: () => void
    onFilterSelection: (ids: string[]) => void
    onToggleProgram: (programId: string) => void
    onClearSelection: () => void
    onOpenProgram: (programId: string) => void
}

export function ComparePage({
    selectedIds,
    preferredSessionId,
    onGoToRecommendations,
    onFilterSelection,
    onToggleProgram,
    onClearSelection,
    onOpenProgram,
}: ComparePageProps) {
    const { token } = useAuth()

    const [cards, setCards] = useState<P4ProgramCard[]>([])
    const [recByProgramId, setRecByProgramId] = useState<Record<string, RecommendationRead>>({})
    const [isLoadingRecommendations, setIsLoadingRecommendations] = useState(true)
    const [isLoadingCards, setIsLoadingCards] = useState(false)
    const [error, setError] = useState<string | null>(null)

    useEffect(() => {
        setRecByProgramId({})
        if (!token) {
            setIsLoadingRecommendations(false)
            return
        }
        const controller = new AbortController()
        setIsLoadingRecommendations(true)

        getSessions(token, 0, 50, controller.signal)
            .then(async (sessions) => {
                if (controller.signal.aborted) {
                    return
                }
                const completed = sessions.filter(s => s.status === 'completed' && s.profile_confirmed)
                const confirmed = completed.find(s => s.id === preferredSessionId)
                    ?? completed[completed.length - 1]
                if (!confirmed) {
                    setRecByProgramId({})
                    return
                }
                const recs = await getSessionRecommendations(
                    confirmed.id,
                    token,
                    2000,
                    controller.signal,
                )
                if (controller.signal.aborted) {
                    return
                }
                const map: Record<string, RecommendationRead> = {}
                for (const item of [...recs.recommendations, ...recs.location_to_verify]) {
                    map[item.program_id] = item
                }
                setRecByProgramId(map)
            })
            .catch((err) => {
                if (!controller.signal.aborted) {
                    setError(err instanceof ApiError ? err.message : 'Unable to load your recommendations.')
                }
            })
            .finally(() => {
                if (!controller.signal.aborted) setIsLoadingRecommendations(false)
            })

        return () => controller.abort()
    }, [token, preferredSessionId])

    useEffect(() => {
        if (isLoadingRecommendations || error) return
        const allowed = selectedIds.filter(id => recByProgramId[id])
        if (allowed.length !== selectedIds.length) onFilterSelection(allowed)
    }, [isLoadingRecommendations, error, selectedIds, recByProgramId, onFilterSelection])

    useEffect(() => {
        const allowed = selectedIds.filter(id => recByProgramId[id])
        setCards([])
        if (allowed.length === 0 || isLoadingRecommendations) {
            setIsLoadingCards(false)
            return
        }

        const controller = new AbortController()
        setIsLoadingCards(true)

        Promise.all(
            allowed.map((id) => getP4ProgramCard(id, controller.signal)),
        )
            .then((loaded) => {
                if (!controller.signal.aborted) {
                    setError(null)
                    setCards(loaded)
                }
            })
            .catch((err) => {
                if (err instanceof DOMException && err.name === 'AbortError') {
                    return
                }
                setError(
                    err instanceof ApiError
                        ? err.message
                        : 'Unable to load selected program cards.',
                )
            })
            .finally(() => {
                if (!controller.signal.aborted) {
                    setIsLoadingCards(false)
                }
            })

        return () => controller.abort()
    }, [selectedIds, recByProgramId, isLoadingRecommendations])

    const activeCards = cards.filter(card => selectedIds.includes(card.program_id) && recByProgramId[card.program_id])
    const activeRecByProgramId = token ? recByProgramId : {}

    return (
        <div className="workspace-stack">
            <section className="panel">
                <div className="panel-heading">
                    <div>
                        <h2>Compare Academic Programs</h2>
                        <p>
                            Compare only the recommendations you selected, side by side.
                        </p>
                        <button type="button" className="btn-secondary btn-sm" onClick={onGoToRecommendations}>Back to recommendations</button>
                    </div>
                    {selectedIds.length > 0 && (
                        <button
                            type="button"
                            className="btn-secondary btn-sm"
                            onClick={onClearSelection}
                        >
                            Clear selection ({selectedIds.length})
                        </button>
                    )}
                </div>

                {error && <StatusBanner tone="error" message={error} />}

            </section>

            <section className="panel">
                <h3>Side-by-side comparison</h3>

                {isLoadingCards || isLoadingRecommendations ? (
                    <LoadingCard label="Loading program comparison cards..." />
                ) : activeCards.length === 0 ? (
                    <EmptyCard
                        title="No recommendations selected"
                        description="Open a recommendation and click Add to comparison. You can compare up to four selected programmes."
                    />
                ) : (
                    <div className="table-scroll">
                        <table className="compare-table">
                            <thead>
                                <tr>
                                    <th scope="col">Criterion</th>
                                    {activeCards.map((card) => (
                                        <th key={card.program_id} scope="col">
                                            <div className="compare-col-header">
                                                <span>{englishProgram(card.program_id, card.name)}</span>
                                                <button
                                                    type="button"
                                                    className="btn-link"
                                                    onClick={() => onToggleProgram(card.program_id)}
                                                >
                                                    Remove
                                                </button>
                                            </div>
                                        </th>
                                    ))}
                                </tr>
                            </thead>
                            <tbody>
                                <tr>
                                    <th scope="row">Institution</th>
                                    {activeCards.map((card) => (
                                        <td key={card.program_id}>
                                            <strong>{card.institution.name}</strong>
                                            {card.institution.acronym
                                                ? ` (${card.institution.acronym})`
                                                : ''}
                                        </td>
                                    ))}
                                </tr>
                                <tr>
                                    <th scope="row">City &amp; Sector</th>
                                    {activeCards.map((card) => (
                                        <td key={card.program_id}>
                                            {card.institution.city ?? 'City to verify'} ·{' '}
                                            {formatCodeLabel(card.institution.sector)}
                                        </td>
                                    ))}
                                </tr>
                                <tr>
                                    <th scope="row">Academic Field</th>
                                    {activeCards.map((card) => (
                                        <td key={card.program_id}>
                                            {formatCodeLabel(card.field)}
                                        </td>
                                    ))}
                                </tr>
                                <tr>
                                    <th scope="row">Degree / Duration</th>
                                    {activeCards.map((card) => (
                                        <td key={card.program_id}>
                                            {englishCatalogueText(card.degree_type ?? '-')} ·{' '}
                                            {card.duration_note ?? formatDuration(card.duration_months)}
                                        </td>
                                    ))}
                                </tr>
                                <tr>
                                    <th scope="row">Entry Route</th>
                                    {activeCards.map((card) => (
                                        <td key={card.program_id}>
                                            {card.direct_post_bac
                                                ? 'Direct post-Bac'
                                                : formatCodeLabel(card.entry_route)}
                                        </td>
                                    ))}
                                </tr>
                                <tr>
                                    <th scope="row">Annual Cost</th>
                                    {activeCards.map((card) => (
                                        <td key={card.program_id}>{card.annual_tuition_range
                                            ? `${card.annual_tuition_range[0].toLocaleString('en-US')}–${card.annual_tuition_range[1].toLocaleString('en-US')} MAD / year (published range)`
                                            : formatMad(card.annual_cost)}</td>
                                    ))}
                                </tr>
                                <tr>
                                    <th scope="row">Compatibility (not admission prob.)</th>
                                    {activeCards.map((card) => {
                                        const rec = activeRecByProgramId[card.program_id]
                                        return (
                                            <td key={card.program_id}>
                                                {rec ? (
                                                    <>
                                                        <strong>
                                                            {rec.score !== null
                                                                ? `${rec.score.toFixed(2)}`
                                                                : 'Score unavailable'}
                                                        </strong>
                                                        <div className="muted-text">
                                                            {formatCodeLabel(
                                                                rec.constraints.eligibility,
                                                            )}{' '}
                                                            ·{' '}
                                                            {formatCodeLabel(
                                                                rec.constraints.feasibility,
                                                            )}
                                                        </div>
                                                    </>
                                                ) : (
                                                    <span className="muted-text">
                                                        Not computed (confirm questionnaire session)
                                                    </span>
                                                )}
                                            </td>
                                        )
                                    })}
                                </tr>
                                <tr>
                                    <th scope="row">Admission Verification</th>
                                    {activeCards.map((card) => (
                                        <td key={card.program_id}>
                                            <VerificationBadge
                                                verified={card.admissions_current_verified}
                                            />
                                            <div className="muted-text">
                                                {card.academic_year ?? (card.documented_academic_year ? `${card.documented_academic_year} (teaching calendar)` : 'Year not published')} ·{' '}
                                                {formatCodeLabel(card.eligibility)}
                                            </div>
                                        </td>
                                    ))}
                                </tr>
                                <tr>
                                    <th scope="row">Official Sources</th>
                                    {activeCards.map((card) => (
                                        <td key={card.program_id}>
                                            {card.sources.map((src) => (
                                                <div key={src.source_id} className="compare-source">
                                                    <a
                                                        href={src.url}
                                                        target="_blank"
                                                        rel="noopener noreferrer"
                                                        className="text-link"
                                                    >
                                                        {src.title}
                                                    </a>
                                                </div>
                                            ))}
                                            <button
                                                type="button"
                                                className="btn-link"
                                                onClick={() => onOpenProgram(card.program_id)}
                                            >
                                                Full program card
                                            </button>
                                        </td>
                                    ))}
                                </tr>
                            </tbody>
                        </table>
                    </div>
                )}
            </section>
        </div>
    )
}

export default ComparePage
import { englishCatalogueText, englishProgram } from '../../utils/catalogueEnglish'
