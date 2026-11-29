import { choiceLabel, questionText } from '../../utils/questionnaireFields'
import { useState, type FormEvent } from 'react'
import type {
    JsonValue,
    QuestionnaireAnswerData,
    QuestionnaireQuestion,
    QuestionnaireState,
    Session,
} from '../../types/questionnaire'
import { formatDateTime } from '../../utils/formatters'
import { EmptyCard, LoadingCard, StatusBanner } from '../common/StateFeedback'

type QuestionnairePanelProps = {
    sessions: Session[]
    activeSessionId: number | null
    state: QuestionnaireState | null
    question: QuestionnaireQuestion | null
    profile: Record<string, JsonValue> | null
    profileConfirmed: boolean
    answer: string
    notice: string | null
    isLoadingSessions: boolean
    isLoadingState: boolean
    isSubmitting: boolean
    error: string | null
    errorDetails: string[]
    onAnswerChange: (value: string) => void
    onSelectSession: (sessionId: number) => void
    onStartNew: () => void
    onSubmit: (overrideAnswer?: string) => void
    onCorrect: (questionCode: string, newAnswerText: string) => Promise<boolean>
    onConfirm: () => void
    onReopen: () => void
    onDismissNotice: () => void
    onViewRecommendations: (sessionId: number) => void
}

function getQuickChoices(questionCode: string): string[] {
    if (questionCode === 'bac') {
        return [
            'Sciences mathématiques A',
            'Sciences mathématiques B',
            'Sciences physiques',
            'Sciences de la vie et de la Terre',
            'Sciences agronomiques',
            'Sciences économiques',
            'Sciences de gestion comptable',
            'Sciences et technologies électriques',
            'Sciences et technologies mécaniques',
            'Lettres',
            'Sciences humaines',
            'Arts appliqués',
            'Enseignement originel – Langue arabe',
            'Enseignement originel – Sciences de la charia',
            'Bac professionnel – Commerce',
            'Bac professionnel – Comptabilité',
            'Bac professionnel – Gestion administrative',
            'Bac professionnel – Logistique',
        ]
    }
    if (questionCode === 'mobilite') {
        return ['Yes', 'No', 'Not sure']
    }
    if (questionCode === 'precision_bac') {
        return ['A', 'B', 'Not sure']
    }
    if (questionCode === 'type_etablissement') {
        return ['Public', 'Private', 'Both (public and private)', 'No preference']
    }
    if (questionCode === 'interets') return ["informatique", "data_ia", "mathematiques", "physique", "biologie", "sante", "ingenierie", "commerce_gestion", "economie_finance", "droit", "lettres_langues", "sciences_humaines", "arts_design", "education", "environnement", "tourisme_hotellerie", "agriculture"]
    if (questionCode === 'competences_declarees') return ["analyse", "raisonnement_logique", "resolution_problemes", "programmation", "analyse_statistique", "recherche_documentaire", "experimentation_scientifique", "communication", "travail_equipe", "organisation", "creativite", "gestion_projet", "expression_ecrite", "langues_etrangeres"]
    if (questionCode === 'objectif') return ["analyste_donnees", "developpeur_logiciel", "ingenieur_informatique", "analyste_cybersecurite", "administrateur_reseaux", "biologiste", "technicien_laboratoire", "chercheur_scientifique", "analyste_financier", "responsable_marketing", "chef_projet", "enseignant", "professionnel_sante", "ingenieur_industriel", "juriste", "designer_graphique"]
    if (questionCode === 'ville_souhaitee' || questionCode === 'autres_villes') return ["Agadir", "Ait Melloul", "Al Hoceima", "Beni-Mellal", "Berkene", "Berrechid", "Bouskoura", "Béni Mellal", "Casablanca", "Dakhla", "EL Kelâa des Sraghna", "El Jadida", "Errachidia", "Es-Semara", "Essaouira", "Fquih Ben Salah", "Fès", "Guelmim", "Khouribga", "Khénifra", "Kssar El Kébir", "Kénitra", "Larache", "Laâyoune", "Marrakech", "Meknès", "Mohammadia", "Mohammedia", "Nador", "Ouarzazate", "Oujda", "Rabat", "Safi", "Salé", "Salé El Jadida", "Settat", "Sidi Bennour", "Sidi Yahya Zaer", "Tanger", "Taroudant", "Taza", "Tétouan"]
    if (questionCode === 'precision_interets') return ['Building software', 'Solving mathematical problems', 'Laboratory work', 'Designing', 'Writing', 'Helping people', 'Working outdoors', 'Managing projects', 'Exploring other activities']
    if (questionCode === 'budget_annuel_max') return ['0', '5000', '10000', '20000', '30000', '50000', '75000', '100000', '150000', '200000']
    if (questionCode.startsWith('coeff:')) return Array.from({ length: 20 }, (_, i) => String(i + 1))
    return []
}

function isGrade(code: string) {
    return code.startsWith('note:') || code === 'examen_national' || code === 'examen_regional'
}

function AnswerInput({ code, value, change, disabled }: {
    code: string, value: string, change: (value: string) => void, disabled: boolean
}) {
    if (isGrade(code)) {
        return <input aria-label="Grade out of 20" type="text" inputMode="decimal"
            placeholder="e.g. 15.75"
            required value={value} onChange={event => change(event.target.value)} disabled={disabled} />
    }
    const choices = getQuickChoices(code)
    const multi = ['interets', 'competences_declarees', 'autres_villes'].includes(code)
    const selected = multi ? value.split(', ').filter(Boolean) : [value].filter(Boolean)
    if (['budget_annuel_max', 'ville_souhaitee', 'precision_interets'].includes(code)) {
        return <><input aria-label="Your answer" list={code + '-suggestions'} value={value}
            type={code === 'budget_annuel_max' ? 'number' : 'text'} min={0} step={1}
            onChange={event => change(event.target.value)} disabled={disabled} />
            <datalist id={code + '-suggestions'}>{choices.map(choice => <option key={choice} value={choice} />)}</datalist></>
    }
    return <select aria-label="Your answer" multiple={multi} required={code === 'bac' || code.startsWith('coeff:')} disabled={disabled}
        value={multi ? selected : value} onChange={event => change(
            Array.from(event.target.selectedOptions, option => option.value).join(', ')
        )}>
        {!multi && <option value="">Select an option</option>}
        {Array.from(new Set([...choices, ...selected])).map(choice =>
            <option key={choice} value={choice}>{choiceLabel(choice)}</option>)}
    </select>
}

function QuestionnairePanel({
    sessions,
    activeSessionId,
    state,
    question,
    profile,
    profileConfirmed,
    answer,
    notice,
    isLoadingSessions,
    isLoadingState,
    isSubmitting,
    error,
    errorDetails,
    onAnswerChange,
    onSelectSession,
    onStartNew,
    onSubmit,
    onCorrect,
    onConfirm,
    onReopen,
    onDismissNotice,
    onViewRecommendations,
}: QuestionnairePanelProps) {
    const [editingCode, setEditingCode] = useState<string | null>(null)
    const [editText, setEditText] = useState('')

    const savedAnswers: QuestionnaireAnswerData[] = state
        ? Object.values(state.answers)
        : []
    const isCompleted = state?.status === 'completed'
    const isReadyToConfirm =
        state?.status === 'in_progress' && question === null && activeSessionId !== null

    function handleSubmit(event: FormEvent<HTMLFormElement>) {
        event.preventDefault()
        onSubmit()
    }

    async function handleSaveCorrection(event: FormEvent<HTMLFormElement>) {
        event.preventDefault()
        if (!editingCode) {
            return
        }
        const ok = await onCorrect(editingCode, editText)
        if (ok) {
            setEditingCode(null)
            setEditText('')
        }
    }



    return (
        <div className="workspace-stack">
            <section className="panel">
                <div className="panel-heading">
                    <div>
                        <span className="eyebrow">Adaptive orientation engine</span>
                        <h2>Orientation Questionnaire</h2>
                        <p>
                            The backend engine selects each question based on your previous responses.
                            You can resume a session, correct earlier answers, and confirm when ready.
                        </p>
                    </div>
                    <button
                        type="button"
                        className="btn-primary"
                        onClick={onStartNew}
                        disabled={isSubmitting || isLoadingSessions}
                    >
                        {isSubmitting && !activeSessionId ? 'Creating...' : 'New session'}
                    </button>
                </div>

                {sessions.length > 0 && (
                    <div className="session-bar" aria-label="Saved questionnaire sessions">
                        <span className="session-bar-label">Your sessions:</span>
                        <div className="session-pills">
                            {sessions.map((session) => {
                                const isActive = session.id === activeSessionId
                                return (
                                    <button
                                        key={session.id}
                                        type="button"
                                        className={
                                            isActive ? 'session-pill active' : 'session-pill'
                                        }
                                        onClick={() => onSelectSession(session.id)}
                                        disabled={isLoadingState || isSubmitting}
                                    >
                                        <span>Session #{session.id}</span>
                                        <span
                                            className={
                                                session.profile_confirmed
                                                    ? 'pill-dot confirmed'
                                                    : 'pill-dot'
                                            }
                                            title={
                                                session.profile_confirmed
                                                    ? 'Confirmed'
                                                    : 'In progress'
                                            }
                                        />
                                    </button>
                                )
                            })}
                        </div>
                    </div>
                )}

                {notice && (
                    <StatusBanner
                        tone="info"
                        message={notice}
                        onDismiss={onDismissNotice}
                    />
                )}

                {error && (
                    <StatusBanner
                        tone="error"
                        message={error}
                        details={errorDetails}
                    />
                )}

                {isLoadingSessions || isLoadingState ? (
                    <LoadingCard label="Loading questionnaire session..." />
                ) : activeSessionId === null ? (
                    <EmptyCard
                        title="No orientation session yet"
                        description="Start a new session to tell PathFinder AI about your Bac stream, preferred cities, interests, and budget."
                        action={
                            <button
                                type="button"
                                className="btn-primary"
                                onClick={onStartNew}
                                disabled={isSubmitting}
                            >
                                Start questionnaire
                            </button>
                        }
                    />
                ) : (
                    <div className="questionnaire-grid">
                        <div className="questionnaire-main">
                            <div className="session-meta-strip">
                                <span>
                                    <strong>Session #{activeSessionId}</strong>
                                </span>
                                <span>
                                    Status:{' '}
                                    <strong className={profileConfirmed ? 'text-verified' : ''}>
                                        {profileConfirmed
                                            ? 'Confirmed'
                                            : isReadyToConfirm
                                                ? 'Ready for confirmation'
                                                : 'In progress'}
                                    </strong>
                                </span>
                                <span>
                                    Answered: <strong>{savedAnswers.length}</strong>
                                </span>
                            </div>

                            {question && state?.status === 'in_progress' && (
                                <form className="question-card" onSubmit={handleSubmit}>
                                    <div className="question-code-badge">
                                        Question: <code>{question.question_code}</code>
                                    </div>
                                    <h3>{questionText(question.question_code, question.question_text)}</h3>

                                    <AnswerInput code={question.question_code} value={answer} change={onAnswerChange} disabled={isSubmitting} />

                                    <div className="form-actions">
                                        <button
                                            type="submit"
                                            className="btn-primary"
                                            disabled={isSubmitting}
                                        >
                                            {isSubmitting ? 'Sending...' : 'Submit answer'}
                                        </button>
                                        <button
                                            type="button"
                                            className="btn-secondary"
                                            disabled={isSubmitting || isGrade(question.question_code) || question.question_code.startsWith('coeff:') || question.question_code === 'bac'}
                                            onClick={() => onSubmit('')}
                                        >
                                            Skip / Send blank
                                        </button>
                                    </div>
                                </form>
                            )}

                            {isReadyToConfirm && (
                                <div className="question-card confirm-card">
                                    <h3>All applicable questions are answered</h3>
                                    <p>
                                        Review your saved answers before confirming your profile
                                        and generating recommendations.
                                    </p>
                                    <div className="form-actions">
                                        <button
                                            type="button"
                                            className="btn-primary"
                                            onClick={onConfirm}
                                            disabled={isSubmitting}
                                        >
                                            {isSubmitting
                                                ? 'Confirming...'
                                                : 'Confirm and continue to profile'}
                                        </button>
                                    </div>
                                </div>
                            )}

                            {isCompleted && profileConfirmed && (
                                <div className="question-card confirmed-card">
                                    <h3>Questionnaire confirmed</h3>
                                    <p>
                                        Your session is confirmed. You can view your personalized
                                        exploration recommendations or reopen the session to edit answers.
                                        Reopening temporarily disables recommendations until you confirm again.
                                    </p>
                                    <div className="form-actions">
                                        <button
                                            type="button"
                                            className="btn-primary"
                                            onClick={() => onViewRecommendations(activeSessionId)}
                                        >
                                            View profile
                                        </button>
                                        <button
                                            type="button"
                                            className="btn-secondary"
                                            onClick={onReopen}
                                            disabled={isSubmitting}
                                        >
                                            {isSubmitting ? 'Reopening...' : 'Reopen for corrections'}
                                        </button>
                                    </div>
                                </div>
                            )}

                        </div>

                        <aside className="questionnaire-sidebar">
                            <h4>Saved Answers ({savedAnswers.length})</h4>
                            {savedAnswers.length === 0 ? (
                                <p className="muted-text">
                                    Your submitted answers will appear here so you can review or correct them.
                                </p>
                            ) : (
                                <ul className="saved-answers-list">
                                    {savedAnswers.map((item) => {
                                        const isEditing = editingCode === item.question_code
                                        return (
                                            <li key={item.question_code} className="saved-answer-item">
                                                <div className="saved-answer-header">
                                                    <code>{item.question_code}</code>
                                                    {state?.status === 'in_progress' && !isEditing && !(profile?.coefficients_auto && item.question_code.startsWith('coeff:')) && (
                                                        <button
                                                            type="button"
                                                            className="btn-link"
                                                            onClick={() => {
                                                                setEditingCode(item.question_code)
                                                                setEditText(item.answer_text)
                                                            }}
                                                        >
                                                            Correct
                                                        </button>
                                                    )}
                                                </div>
                                                <p className="saved-question-text">{questionText(item.question_code, item.question_text)}</p>
                                                {!isEditing ? (
                                                    <p className="saved-answer-value">
                                                        {item.answer_text.trim()
                                                            ? choiceLabel(item.answer_text)
                                                            : '(Skipped / blank)'}
                                                    </p>
                                                ) : (
                                                    <form
                                                        className="inline-edit-form"
                                                        onSubmit={handleSaveCorrection}
                                                    >
                                                        <AnswerInput code={item.question_code} value={editText} change={setEditText} disabled={isSubmitting} />
                                                        <div className="inline-edit-actions">
                                                            <button
                                                                type="submit"
                                                                className="btn-primary btn-sm"
                                                                disabled={isSubmitting}
                                                            >
                                                                Save
                                                            </button>
                                                            <button
                                                                type="button"
                                                                className="btn-ghost btn-sm"
                                                                onClick={() => setEditingCode(null)}
                                                            >
                                                                Cancel
                                                            </button>
                                                        </div>
                                                    </form>
                                                )}
                                            </li>
                                        )
                                    })}
                                </ul>
                            )}
                            {sessions.find((s) => s.id === activeSessionId)?.created_at && (
                                <p className="muted-text sidebar-footnote">
                                    Started{' '}
                                    {formatDateTime(
                                        sessions.find((s) => s.id === activeSessionId)?.created_at,
                                    )}
                                </p>
                            )}
                        </aside>
                    </div>
                )}
            </section>
        </div>
    )
}

export default QuestionnairePanel
