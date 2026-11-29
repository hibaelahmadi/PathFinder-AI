import { useCallback, useEffect, useState } from 'react'
import './App.css'
import './journey.css'

import { useAuth } from './contexts/AuthContext'
import { useQuestionnaire } from './hooks/useQuestionnaire'
import type { AppPage } from './types/navigation'

import AdminPage from './components/admin/AdminPage'
import AuthForm from './components/auth/AuthForm'
import ChatPanel from './components/chat/ChatPanel'
import { ProgramCardModal } from './components/common/ProgramCardModal'
import {
    LoadingCard,
    ProtectedGate,
    StatusBanner,
} from './components/common/StateFeedback'
import ComparePage from './components/compare/ComparePage'
import Dashboard from './components/dashboard/Dashboard'
import Header from './components/layout/Header'
import PathwaysPage from './components/pathways/SelectedPathwaysPage'
import ProfilePage from './components/profile/ProfilePage'
import QuestionnairePanel from './components/questionnaire/QuestionnairePanel'
import RecommendationsPage from './components/recommendations/RecommendationsPage'

const VALID_PAGES: AppPage[] = [
    'dashboard',
    'questionnaire',
    'profile',
    'recommendations',
    'compare',
    'pathways',
    'assistant',
    'admin',
]

const JOURNEY: { page: AppPage; label: string; description: string }[] = [
    { page: 'questionnaire', label: 'Questionnaire', description: 'Tell us about yourself and your ambitions.' },
    { page: 'profile', label: 'Profile', description: 'Review your academic background and preferences.' },
    { page: 'recommendations', label: 'Recommendations', description: 'Discover programmes that fit your profile.' },
    { page: 'compare', label: 'Compare', description: 'Compare the programmes you shortlisted.' },
    { page: 'pathways', label: 'Pathways', description: 'Visualise your route to your future career.' },
]

function parsePageFromHash(): AppPage {
    const raw = window.location.hash.replace(/^#\/?/, '').trim() as AppPage
    return VALID_PAGES.includes(raw) ? raw : 'dashboard'
}

function App() {
    const {
        user,
        isLoading: isAuthLoading,
        sessionExpiredMessage,
        clearSessionExpiredMessage,
    } = useAuth()
    const questionnaire = useQuestionnaire()

    const [currentPage, setCurrentPage] = useState<AppPage>(parsePageFromHash)
    const [isAuthOpen, setIsAuthOpen] = useState(false)
    const [selectedCompareIds, setSelectedCompareIds] = useState<string[]>([])
    const [inspectedProgramId, setInspectedProgramId] = useState<string | null>(null)
    const [preferredSessionId, setPreferredSessionId] = useState<number | null>(null)
    useEffect(() => {
        setSelectedCompareIds([])
        setPreferredSessionId(null)
        setInspectedProgramId(null)
    }, [user?.id])
    const profileProps = {
        state: questionnaire.state, sessionId: questionnaire.activeSessionId,
        loading: questionnaire.isLoadingSessions || questionnaire.isLoadingState,
        error: questionnaire.error, onQuestionnaire: () => navigate('questionnaire'),
    }

    const navigate = useCallback((page: AppPage) => {
        setCurrentPage(page)
        const targetHash = `#/${page}`
        if (window.location.hash !== targetHash) {
            window.location.hash = targetHash
        }
        window.scrollTo({ top: 0, behavior: 'smooth' })
    }, [])

    useEffect(() => {
        function handleHashChange() {
            setCurrentPage(parsePageFromHash())
        }
        window.addEventListener('hashchange', handleHashChange)
        return () => window.removeEventListener('hashchange', handleHashChange)
    }, [])

    useEffect(() => {
        if (!isAuthOpen) {
            return
        }
        function handleKey(event: KeyboardEvent) {
            if (event.key === 'Escape') {
                setIsAuthOpen(false)
            }
        }
        window.addEventListener('keydown', handleKey)
        return () => window.removeEventListener('keydown', handleKey)
    }, [isAuthOpen])

    function toggleCompareProgram(programId: string) {
        setSelectedCompareIds((prev) => {
            if (prev.includes(programId)) {
                return prev.filter((id) => id !== programId)
            }
            if (prev.length >= 4) {
                return prev
            }
            return [...prev, programId]
        })
    }

    function addToCompareAndOpen(programId: string) {
        setSelectedCompareIds((prev) => {
            if (prev.includes(programId) || prev.length >= 4) {
                return prev
            }
            return [...prev, programId]
        })
        // Keep the student on Recommendations while building a shortlist.
    }

    function renderMainContent() {
        if (isAuthLoading) {
            return (
                <section className="panel">
                    <LoadingCard label="Restoring session..." />
                </section>
            )
        }

        switch (currentPage) {
            case 'dashboard':
                return (
                    <Dashboard
                        onNavigate={navigate}
                        onSignIn={() => setIsAuthOpen(true)}
                        onOpenProgram={setInspectedProgramId}
                        profileProps={profileProps}
                    />
                )

            case 'questionnaire':
                if (!user) {
                    return (
                        <ProtectedGate
                            title="Sign in to access the orientation questionnaire"
                            description="Your questionnaire sessions, answers, and profile snapshot are stored privately under your account."
                            onSignIn={() => setIsAuthOpen(true)}
                        />
                    )
                }
                return (
                    <QuestionnairePanel
                        sessions={questionnaire.sessions}
                        activeSessionId={questionnaire.activeSessionId}
                        state={questionnaire.state}
                        question={questionnaire.currentQuestion}
                        profile={questionnaire.profile}
                        profileConfirmed={questionnaire.profileConfirmed}
                        answer={questionnaire.answer}
                        notice={questionnaire.notice}
                        isLoadingSessions={questionnaire.isLoadingSessions}
                        isLoadingState={questionnaire.isLoadingState}
                        isSubmitting={questionnaire.isSubmitting}
                        error={questionnaire.error}
                        errorDetails={questionnaire.errorDetails}
                        onAnswerChange={questionnaire.setAnswer}
                        onSelectSession={(id) => questionnaire.selectSession(id)}
                        onStartNew={questionnaire.startNewSession}
                        onSubmit={questionnaire.submitAnswer}
                        onCorrect={questionnaire.correctAnswer}
                        onConfirm={async () => {
                            const sessionId = questionnaire.activeSessionId
                            if (await questionnaire.confirmSession() && sessionId !== null) {
                                setSelectedCompareIds([])
                                setPreferredSessionId(sessionId)
                                navigate('profile')
                            }
                        }}
                        onReopen={questionnaire.reopenSession}
                        onDismissNotice={questionnaire.clearNotice}
                        onViewRecommendations={(sessionId) => {
                            if (preferredSessionId !== sessionId) setSelectedCompareIds([])
                            setPreferredSessionId(sessionId)
                            navigate('profile')
                        }}
                    />
                )

            case 'profile':
                if (!user) {
                    return (
                        <ProtectedGate
                            title="Sign in to view your student profile"
                            description="Store your Bac stream, subject grades, interests, skills, city, and budget."
                            onSignIn={() => setIsAuthOpen(true)}
                        />
                    )
                }
                return (
                    <ProfilePage
                        {...profileProps}
                    />
                )

            case 'recommendations':
                if (!user) {
                    return (
                        <ProtectedGate
                            title="Sign in to view personalized recommendations"
                            description="Recommendations are computed from your confirmed orientation questionnaire session."
                            onSignIn={() => setIsAuthOpen(true)}
                        />
                    )
                }
                return (
                    <RecommendationsPage
                        selectedIds={selectedCompareIds}
                        onSelectSession={(id) => {
                            if (preferredSessionId !== id) setSelectedCompareIds([])
                            setPreferredSessionId(id)
                        }}
                        preferredSessionId={
                            preferredSessionId ?? questionnaire.activeSessionId
                        }
                        onOpenProgram={setInspectedProgramId}
                        onGoToQuestionnaire={() => navigate('questionnaire')}
                    />
                )

            case 'compare':
                if (!user) {
                    return <ProtectedGate title="Sign in to compare recommendations" description="Select programmes from your personalized recommendations." onSignIn={() => setIsAuthOpen(true)} />
                }
                return (
                    <ComparePage
                        selectedIds={selectedCompareIds}
                        preferredSessionId={preferredSessionId ?? questionnaire.activeSessionId}
                        onGoToRecommendations={() => navigate('recommendations')}
                        onFilterSelection={setSelectedCompareIds}
                        onToggleProgram={toggleCompareProgram}
                        onClearSelection={() => setSelectedCompareIds([])}
                        onOpenProgram={setInspectedProgramId}
                    />
                )

            case 'pathways':
                if (!user) {
                    return <ProtectedGate title="Sign in to view your academic pathways" description="Select personalised recommendations to see the academic route to your career goal." onSignIn={() => setIsAuthOpen(true)} />
                }
                return (
                    <PathwaysPage
                        selectedIds={selectedCompareIds}
                        preferredSessionId={preferredSessionId ?? questionnaire.activeSessionId}
                        onGoToRecommendations={() => navigate('recommendations')}
                        onOpenProgram={setInspectedProgramId}
                    />
                )

            case 'assistant':
                if (!user) {
                    return (
                        <ProtectedGate
                            title="Sign in to search official documentary evidence"
                            description="Evidence search queries the backend retrieval index and requires an authenticated student or admin account."
                            onSignIn={() => setIsAuthOpen(true)}
                        />
                    )
                }
                return <ChatPanel onOpenProgram={setInspectedProgramId} />

            case 'admin':
                if (!user) {
                    return (
                        <ProtectedGate
                            title="Sign in with an admin account"
                            description="Administrative diagnostics require an authenticated administrator account."
                            onSignIn={() => setIsAuthOpen(true)}
                        />
                    )
                }
                return <AdminPage />
        }
    }

    const step = JOURNEY.findIndex(item => item.page === currentPage)
    const next = JOURNEY[step + 1]
    const profileReady = questionnaire.profileConfirmed && questionnaire.state?.status === 'completed'
    const mayContinue = currentPage === 'profile' ? profileReady
        : currentPage === 'recommendations' || currentPage === 'compare' || currentPage === 'pathways'
            ? selectedCompareIds.length > 0 : true

    return (
        <div className="app-container">
            <Header
                currentPage={currentPage}
                onNavigate={navigate}
                onSignIn={() => setIsAuthOpen(true)}
            />

            {sessionExpiredMessage && (
                <div className="top-banner-wrap">
                    <StatusBanner
                        tone="warning"
                        message={sessionExpiredMessage}
                        action={
                            <button
                                type="button"
                                className="btn-primary btn-sm"
                                onClick={() => setIsAuthOpen(true)}
                            >
                                Sign in
                            </button>
                        }
                        onDismiss={clearSessionExpiredMessage}
                    />
                </div>
            )}

            <main className="page-main">
                {user && step >= 0 && (
                    <section className="journey-banner" aria-label="Your orientation journey">
                        <div className="journey-heading">
                            <div><span className="journey-kicker">YOUR ORIENTATION JOURNEY</span><h2>{JOURNEY[step].label}</h2><p>{JOURNEY[step].description}</p></div>
                            <div className="journey-heading-actions">
                                <span className="journey-step-count">Step {step + 1} of {JOURNEY.length}</span>
                                {next && currentPage !== 'questionnaire' && mayContinue && (
                                    <button type="button" className="journey-quick-next" onClick={() => navigate(next.page)}>Continue to {next.label}</button>
                                )}
                            </div>
                        </div>
                        <div className="journey-progress" role="progressbar" aria-label="Current journey step" aria-valuemin={1} aria-valuemax={JOURNEY.length} aria-valuenow={step + 1}><div style={{ width: `${(step + 1) / JOURNEY.length * 100}%` }} /></div>
                        <nav className="journey-stages" aria-label="Orientation steps">
                            {JOURNEY.map((item, index) => (
                                <button key={item.page} type="button" className={`journey-stage ${index === step ? 'current' : index < step ? 'previous' : ''}`} aria-current={index === step ? 'step' : undefined} onClick={() => navigate(item.page)}>
                                    <span className="journey-number">{index + 1}</span><span>{item.label}</span>
                                </button>
                            ))}
                        </nav>
                    </section>
                )}
                {renderMainContent()}
                {user && step >= 0 && currentPage !== 'questionnaire' && (
                    <section className="journey-next" aria-label="Continue your orientation">
                        <div>
                            <strong>{next ? `Next: ${next.label}` : 'Your orientation journey is complete'}</strong>
                            <p>{!mayContinue ? (currentPage === 'profile' ? 'Confirm your questionnaire first.' : 'Select at least one recommendation to continue.') : next ? next.description : 'You can revisit your profile and explore your options at any time.'}</p>
                        </div>
                        <div className="journey-next-actions">
                            <button type="button" className="btn-secondary" onClick={() => navigate(JOURNEY[step - 1].page)}>Back</button>
                            <button type="button" className="btn-primary" disabled={!!next && !mayContinue} onClick={() => navigate(next?.page ?? 'dashboard')}>{next ? `Continue to ${next.label}` : 'Back to dashboard'}</button>
                        </div>
                    </section>
                )}
            </main>

            <footer className="app-footer">
                <p>
                    PathFinder AI · Moroccan post-Bac orientation platform · Compatibility scores
                    are not admission probabilities. Verify requirements via official sources.
                </p>
            </footer>

            {isAuthOpen && (
                <div
                    className="auth-modal-backdrop"
                    role="presentation"
                    onClick={(event) => {
                        if (event.target === event.currentTarget) {
                            setIsAuthOpen(false)
                        }
                    }}
                >
                    <div
                        className="auth-modal"
                        role="dialog"
                        aria-modal="true"
                        aria-labelledby="auth-title"
                    >
                        <AuthForm onClose={() => setIsAuthOpen(false)} />
                    </div>
                </div>
            )}

            {inspectedProgramId && (
                <ProgramCardModal
                    programId={inspectedProgramId}
                    onClose={() => setInspectedProgramId(null)}
                    onCompare={currentPage === 'recommendations' || currentPage === 'compare' ? addToCompareAndOpen : undefined}
                />
            )}
        </div>
    )
}

export default App
