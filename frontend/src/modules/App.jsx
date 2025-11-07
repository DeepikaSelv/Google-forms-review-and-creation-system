import React, { useEffect, useState } from 'react'
import axios from 'axios'

const API_BASE = import.meta.env.VITE_API_BASE || 'http://localhost:8000'

export default function App() {
	const [surveys, setSurveys] = useState([])
	const [title, setTitle] = useState('')
	const [questionsText, setQuestionsText] = useState('')
	const [loading, setLoading] = useState(false)
	const [error, setError] = useState('')

	const fetchSurveys = async () => {
		const res = await axios.get(`${API_BASE}/surveys`)
		setSurveys(res.data)
	}

	useEffect(() => { fetchSurveys() }, [])

	const parseQuestions = () => {
		// Simple parser: newline-separated; prefix with type if provided, else short_answer
		// Format examples:
		// short_answer|What is your name?
		// multiple_choice|Pick one|A;B;C
		return questionsText.split('\n').map(line => line.trim()).filter(Boolean).map(line => {
			const parts = line.split('|')
			const type = parts[0] && parts[1] ? parts[0] : 'short_answer'
			const text = parts[1] ? parts[1] : parts[0]
			const options = parts[2] ? parts[2].split(';').map(o => o.trim()).filter(Boolean) : undefined
			return { text, type, options }
		})
	}

	const submit = async () => {
		setError('')
		setLoading(true)
		try {
			const payload = { title, questions: parseQuestions() }
			const res = await axios.post(`${API_BASE}/surveys`, payload)
			setTitle('')
			setQuestionsText('')
			await fetchSurveys()
		} catch (e) {
			setError(e?.response?.data?.detail || 'Failed to create survey')
		} finally {
			setLoading(false)
		}
	}

	const approve = async (id) => {
		try {
			await axios.post(`${API_BASE}/surveys/${id}/approve`)
			await fetchSurveys()
		} catch (e) {
			alert(e?.response?.data?.detail || 'Failed to approve survey')
		}
	}

	const remove = async (id) => {
		if (!confirm('Are you sure you want to delete this survey?')) {
			return
		}
		try {
			await axios.delete(`${API_BASE}/surveys/${id}`)
			await fetchSurveys()
		} catch (e) {
			alert(e?.response?.data?.detail || 'Failed to delete survey')
		}
	}

	return (
		<div style={{ fontFamily: 'Inter, system-ui, sans-serif', maxWidth: 900, margin: '24px auto', padding: 16 }}>
			<h2>Google Forms Creation & Review</h2>
			<div style={{ border: '1px solid #ddd', borderRadius: 8, padding: 16, marginBottom: 24 }}>
				<h3>Create Survey</h3>
				<input placeholder="Survey title" value={title} onChange={e => setTitle(e.target.value)} style={{ width: '100%', marginBottom: 8, padding: 8 }} />
				<textarea placeholder={"Enter questions (one per line)\nExamples:\nshort_answer|What is your name?\nmultiple_choice|Select one|A;B;C\nparagraph|Tell us your thoughts\ncheckboxes|Select all that apply|Option 1;Option 2;Option 3"} value={questionsText} onChange={e => setQuestionsText(e.target.value)} rows={8} style={{ width: '100%', marginBottom: 8, padding: 8 }} />
				<button onClick={submit} disabled={loading || !title || !questionsText} style={{ padding: '8px 12px' }}>Create</button>
				{error && <div style={{ color: 'red', marginTop: 8 }}>{error}</div>}
			</div>

			<h3>Surveys</h3>
			<div>
				{surveys.length === 0 && (
					<div style={{ padding: 24, textAlign: 'center', color: '#666' }}>
						No surveys yet. Create your first survey above!
					</div>
				)}
				{surveys.map(s => (
					<div key={s.id} style={{ border: '1px solid #eee', borderRadius: 8, padding: 12, marginBottom: 10, display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
						<div>
							<div style={{ fontWeight: 600 }}>{s.title}</div>
							<div style={{ fontSize: 12, color: '#666' }}>Status: {s.status} {s.form_url && (<a href={s.form_url} target="_blank" rel="noreferrer" style={{ marginLeft: 8 }}>Open Form</a>)}</div>
						</div>
						<div style={{ display: 'flex', gap: 8 }}>
							<button onClick={() => approve(s.id)} disabled={s.status !== 'draft'}>Approve</button>
							<button onClick={() => remove(s.id)} style={{ color: 'crimson' }}>Delete</button>
						</div>
					</div>
				))}
			</div>
		</div>
	)
}


