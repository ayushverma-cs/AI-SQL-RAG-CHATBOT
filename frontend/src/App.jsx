import { useEffect, useRef, useState } from 'react'
import { Bot, Database, FileText, LoaderCircle, Paperclip, Send, Sparkles, UserRound, X } from 'lucide-react'

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000/api'

function SourceBadge({ source }) {
  const Icon = source === 'SQL' ? Database : source === 'RAG' ? FileText : Sparkles
  return <span className={`source source-${source.toLowerCase()}`}><Icon size={13} /> {source}</span>
}

export function App() {
  const [messages, setMessages] = useState([{ role: 'assistant', content: 'Hello. Ask about your company data, or upload a PDF to make it part of the conversation.', source: null }])
  const [question, setQuestion] = useState('')
  const [documents, setDocuments] = useState([])
  const [busy, setBusy] = useState(false)
  const [uploading, setUploading] = useState(false)
  const [error, setError] = useState('')
  const inputRef = useRef(null)

  useEffect(() => { inputRef.current?.focus() }, [])

  async function sendQuestion(event) {
    event?.preventDefault()
    const value = question.trim()
    if (!value || busy) return
    setQuestion(''); setError(''); setMessages((current) => [...current, { role: 'user', content: value }]); setBusy(true)
    try {
      const response = await fetch(`${API_URL}/chat`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ question: value }) })
      const data = await response.json()
      if (!response.ok) throw new Error(data.detail || 'The assistant could not answer.')
      setMessages((current) => [...current, { role: 'assistant', content: data.answer, source: data.source }])
    } catch (requestError) { setError(requestError.message) } finally { setBusy(false); inputRef.current?.focus() }
  }

  async function uploadDocument(event) {
    const file = event.target.files?.[0]
    event.target.value = ''
    if (!file) return
    setUploading(true); setError('')
    const body = new FormData(); body.append('file', file)
    try {
      const response = await fetch(`${API_URL}/documents`, { method: 'POST', body })
      const data = await response.json()
      if (!response.ok) throw new Error(data.detail || 'Upload failed.')
      setDocuments((current) => [...current, data.filename])
      setMessages((current) => [...current, { role: 'assistant', content: `${data.filename} is ready. You can now ask questions about it.`, source: 'RAG' }])
    } catch (requestError) { setError(requestError.message) } finally { setUploading(false) }
  }

  return <main className="app-shell">
    <aside className="sidebar">
      <div className="brand"><div className="brand-mark"><Sparkles size={18} /></div><div><strong>Querywise</strong><span>AI data workspace</span></div></div>
      <div className="side-section"><span className="eyebrow">Knowledge base</span><label className="upload-button"><Paperclip size={16} /> {uploading ? 'Processing...' : 'Add PDF'}<input type="file" accept="application/pdf" onChange={uploadDocument} disabled={uploading} /></label></div>
      <div className="document-list">{documents.length === 0 ? <p className="muted">Your uploaded documents will appear here.</p> : documents.map((document) => <div className="document" key={document}><FileText size={15} /><span>{document}</span><X size={14} /></div>)}</div>
      <div className="sidebar-footer"><div className="status-dot" /> <span>Workspace online</span></div>
    </aside>
    <section className="chat-panel">
      <header className="topbar"><div><span className="eyebrow">Conversation</span><h1>Ask your data anything.</h1></div><div className="avatar">A</div></header>
      <div className="message-list">{messages.map((message, index) => <article className={`message-row ${message.role}`} key={`${message.role}-${index}`}><div className="message-icon">{message.role === 'assistant' ? <Bot size={17} /> : <UserRound size={17} />}</div><div className="message-body">{message.role === 'assistant' && <div className="message-meta">Querywise {message.source && <SourceBadge source={message.source} />}</div>}<p>{message.content}</p></div></article>)}{busy && <article className="message-row assistant"><div className="message-icon"><Bot size={17} /></div><div className="message-body"><div className="message-meta">Querywise</div><LoaderCircle className="spin" size={20} /></div></article>}</div>
      {error && <div className="error"><span>{error}</span><button onClick={() => setError('')} aria-label="Dismiss error"><X size={15} /></button></div>}
      <form className="composer" onSubmit={sendQuestion}><input ref={inputRef} value={question} onChange={(event) => setQuestion(event.target.value)} placeholder="Ask about your database or documents..." disabled={busy} /><button className="send-button" type="submit" aria-label="Send question" disabled={busy || !question.trim()}><Send size={17} /></button></form>
      <p className="hint">Answers can be generated from SQL, uploaded documents, or both.</p>
    </section>
  </main>
}
