import type { QuestionnaireState } from '../../types/questionnaire'
import { choiceLabel, fieldLabel } from '../../utils/questionnaireFields'

type Props = {
    state: QuestionnaireState | null
    sessionId: number | null
    loading: boolean
    error: string | null
    onQuestionnaire: () => void
}

export default function ProfilePage({ state, sessionId, loading, error, onQuestionnaire }: Props) {
    const answers = state?.answers ?? {}
    const grades = Object.keys(answers).filter(code => code.startsWith('note:'))
    const scores = grades.map(code => answers[code].answer_value)
        .filter((grade): grade is number => typeof grade === 'number')
    const groups: [string, string[]][] = [
        ['Baccalaureate', ['bac', ...(answers.precision_bac ? ['precision_bac'] : []), 'examen_national', 'examen_regional']],
        ['Regional exam subjects', grades.filter(code => code.startsWith('note:regional:'))],
        ['National exam subjects', grades.filter(code => code.startsWith('note:national:'))],
        ...(grades.some(code => code.split(':').length === 2) ? [['Subject grades', grades.filter(code => code.split(':').length === 2)] as [string, string[]]] : []),
        ['Interests, skills and career goal', ['interets', 'precision_interets', 'competences_declarees', 'objectif']],
        ['Study preferences', ['ville_souhaitee', 'mobilite', ...(answers.autres_villes ? ['autres_villes'] : []), 'type_etablissement', 'budget_annuel_max']],
    ]
    const sections = ['bac', 'examen_national', 'examen_regional', 'interets', 'competences_declarees',
        'objectif', 'ville_souhaitee', 'mobilite', 'type_etablissement', 'budget_annuel_max']
    const filled = sections.filter(code => answers[code]?.answer_text.trim()).length + Number(scores.length > 0)
    return <section className="panel student-profile">
        <h2>Student profile</h2>
        {loading ? <p>Loading questionnaire answers...</p> : error ? <p role="alert">{error}</p> : !state ?
            <p>Start the questionnaire to build your profile.</p> : <>
            <div className="profile-completion"><strong>Profile completion: {filled} of {sections.length + 1} fields filled</strong><div className="profile-progress"><span style={{ width: `${filled / (sections.length + 1) * 100}%` }} /></div></div>
            <p>Answers from questionnaire #{sessionId}. To change an answer, open the questionnaire and select <strong>Correct</strong> under Saved Answers.
                {state.status === 'completed' && ' Select Reopen for corrections first.'}</p>
            {groups.map(([title, codes]) => <section className="profile-group" key={title}>
                <h3>{title}</h3>
                {codes.length === 0 ? <p>No subject grades answered yet.</p> :
                    <dl className="snapshot-grid">{codes.map(code => {
                        const answer = answers[code]
                        let value = answer?.answer_text.trim()
                        if (typeof answer?.answer_value === 'number') {
                            value = code === 'budget_annuel_max' ? `${answer.answer_value} MAD` : `${answer.answer_value}/20`
                        }
                        return <div key={code}><dt>{fieldLabel(code)}</dt>
                            <dd>{value ? choiceLabel(value) : (answer ? 'Skipped' : 'Not answered')}{answers[code.replace(/^note:/, 'coeff:')] && code.startsWith('note:') && ` · coefficient ${answers[code.replace(/^note:/, 'coeff:')].answer_text}`}</dd></div>
                    })}</dl>}
            </section>)}
        </>}
        <button type="button" className="btn-primary" onClick={onQuestionnaire}>Open questionnaire</button>
    </section>
}
