import { useState, useEffect } from 'react'
import './App.css'

const API_BASE = import.meta.env.VITE_API_BASE_URL || 'http://localhost:5000'

const SAMPLE_PROFILES = [
  {
    label: 'AI & Data Science',
    education: 'B.Tech in Artificial Intelligence & Data Science',
    skills: 'Python, Machine Learning, Scikit-learn, Pandas, TensorFlow',
    interests: 'Predictive modeling, neural networks, computer vision',
    sector: 'Data Science and AI',
    location: 'Bengaluru',
  },
  {
    label: 'Mechanical',
    education: 'Diploma in Mechanical Engineering',
    skills: 'AutoCAD, SolidWorks, GD&T, CNC Milling, Lean Manufacturing',
    interests: 'CAD modeling, manufacturing processes, quality control',
    sector: 'Manufacturing and Mechanical',
    location: 'Ahmedabad',
  },
  {
    label: 'Commerce & Finance',
    education: 'Bachelor of Commerce (B.Com)',
    skills: 'Tally, GST, TDS, Bookkeeping, Financial Modeling, Advanced Excel',
    interests: 'Corporate taxation, statutory audit, banking operations',
    sector: 'Finance and Banking',
    location: 'Mumbai',
  },
]

const fmtSkill = (skill) => {
  if (!skill) return ''
  const upper = ['sql','aws','etl','gis','gst','tds','cad','gcp','nlp','api','bi','crm','seo','sem','hr','qa','qc','ui','ux','fpga']
  return skill.split(' ').map(w => {
    const c = w.toLowerCase().replace(/[^a-z0-9]/g,'')
    return upper.includes(c) ? w.toUpperCase() : w.charAt(0).toUpperCase() + w.slice(1)
  }).join(' ')
}

const scoreColor = (s) => {
  const p = s * 100
  if (p >= 50) return '#16a34a'
  if (p >= 30) return '#2563eb'
  if (p >= 15) return '#f59e0b'
  return '#9a9a9a'
}

function App() {
  const [form, setForm] = useState({ education:'', skills:'', interests:'', sector:'', location:'', top_n:5 })
  const [sectors, setSectors] = useState([])
  const [recs, setRecs] = useState([])
  const [skillsToLearn, setSkillsToLearn] = useState([])
  const [almostReady, setAlmostReady] = useState([])
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)
  const [searched, setSearched] = useState(false)

  useEffect(() => {
    fetch(`${API_BASE}/api/sectors`)
      .then(r => r.json())
      .then(d => d.sectors && setSectors(d.sectors))
      .catch(() => setSectors([
        'IT','Data Science and AI','Cybersecurity','Manufacturing and Mechanical',
        'Electrical and Electronics','Finance and Banking','Marketing and Media',
        'Healthcare and Life Sciences','Agriculture and Rural Development',
        'Education and Training','Civil and Infrastructure','HR and Administration',
        'Logistics and Supply Chain','Retail and E-Commerce',
      ]))
  }, [])

  const setField = (e) => {
    const { name, value } = e.target
    setForm(p => ({ ...p, [name]: name === 'top_n' ? Number(value) : value }))
  }

  const applySample = (s) => {
    setForm(p => ({ ...p, education:s.education, skills:s.skills, interests:s.interests, sector:s.sector, location:s.location }))
    setError(null)
  }

  const submit = async (e) => {
    e.preventDefault()
    setError(null)
    if (!form.education.trim()) return setError('Education is required.')
    if (!form.skills.trim()) return setError('Skills are required.')
    setLoading(true)
    setSearched(true)
    try {
      const res = await fetch(`${API_BASE}/api/recommend`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(form),
      })
      const data = await res.json()
      if (!res.ok) throw new Error(data.error || `Error ${res.status}`)
      setRecs(data.recommendations || [])
      setSkillsToLearn(data.skills_to_learn || [])
      setAlmostReady(data.almost_ready || [])
    } catch (err) {
      setError(err.message || 'Failed to fetch. Is the backend running?')
      setRecs([]); setSkillsToLearn([]); setAlmostReady([])
    } finally {
      setLoading(false)
    }
  }

  return (
    <div style={{ display:'flex', flexDirection:'column', minHeight:'100vh' }}>

      {/* NAV */}
      <nav className="app-nav">
        <div className="nav-brand">
          <div className="nav-icon">🎯</div>
          PM Internship Recommender
        </div>
        <div className="nav-links">
          <a href="#">Recommend</a>
          <a href="#">How it Works</a>
          <a href="http://localhost:5000/api/health" target="_blank" rel="noreferrer">API</a>
          <a href="https://github.com/nandkishorrelekar/mini-project" target="_blank" rel="noreferrer">GitHub</a>
        </div>
        <span className="nav-badge">Backend Live</span>
      </nav>

      {/* HERO */}
      <div className="hero">
        <p className="hero-eyebrow">🎓 AI-Powered Career Tool — B.Tech CSE Project</p>
        <h1>Find the Right Internship.<br /><span>Close the Skill Gap.</span></h1>
        <p className="hero-sub">
          Enter your skills and education — get ranked internship matches, learn what skills to pick up next,
          and see which roles you're almost qualified for.
        </p>
        <div className="stats-row">
          <div className="stat-cell">
            <div className="stat-num">70</div>
            <div className="stat-label">Internship listings</div>
          </div>
          <div className="stat-cell">
            <div className="stat-num">14</div>
            <div className="stat-label">Industry sectors</div>
          </div>
          <div className="stat-cell">
            <div className="stat-num">292</div>
            <div className="stat-label">Unique skills tracked</div>
          </div>
          <div className="stat-cell">
            <div className="stat-num">1.00</div>
            <div className="stat-label">Precision@5 score</div>
          </div>
        </div>
      </div>

      {/* BODY */}
      <div className="app-body" style={{ flex: 1 }}>

        {/* SIDEBAR */}
        <aside className="sidebar">
          <div className="sidebar-title">— Candidate Profile</div>

          <div className="quick-fill">
            <div className="quick-fill-label">Quick autofill</div>
            <div className="quick-fill-btns">
              {SAMPLE_PROFILES.map(s => (
                <button key={s.label} className="qbtn" type="button" onClick={() => applySample(s)}>
                  {s.label}
                </button>
              ))}
            </div>
          </div>

          <form className="profile-form" onSubmit={submit}>
            <div className="form-group">
              <label className="form-label">Education <span className="req">*</span></label>
              <input className="form-input" name="education" type="text"
                placeholder="e.g. B.Tech CSE, B.Com, Diploma Mechanical"
                value={form.education} onChange={setField} required />
            </div>

            <div className="form-group">
              <label className="form-label">Skills <span className="req">*</span></label>
              <textarea className="form-textarea" name="skills" rows={3}
                placeholder="e.g. Python, SQL, React, AutoCAD, Tally, ML"
                value={form.skills} onChange={setField} required />
              <span className="form-hint">Comma-separated works best</span>
            </div>

            <div className="form-group">
              <label className="form-label">Career Interests</label>
              <input className="form-input" name="interests" type="text"
                placeholder="e.g. Web dev, predictive modeling, finance"
                value={form.interests} onChange={setField} />
            </div>

            <div className="form-row">
              <div className="form-group">
                <label className="form-label">Sector</label>
                <select className="form-select" name="sector" value={form.sector} onChange={setField}>
                  <option value="">All Sectors</option>
                  {sectors.map(s => <option key={s} value={s}>{s}</option>)}
                </select>
              </div>
              <div className="form-group">
                <label className="form-label">Location</label>
                <input className="form-input" name="location" type="text"
                  placeholder="e.g. Mumbai, Pune"
                  value={form.location} onChange={setField} />
              </div>
            </div>

            <div className="form-group">
              <label className="form-label">Results to show</label>
              <div className="top-n-group">
                {[3,5,10].map(n => (
                  <label key={n} className={`top-n-btn${form.top_n===n?' active':''}`}>
                    <input type="radio" name="top_n" value={n} checked={form.top_n===n} onChange={setField} />
                    {n} Results
                  </label>
                ))}
              </div>
            </div>

            {error && (
              <div className="form-error">⚠️ {error}</div>
            )}

            <button type="submit" className="submit-btn" disabled={loading}>
              {loading ? <><span className="spinner" /> Matching...</> : <>Find Internships →</>}
            </button>
          </form>
        </aside>

        {/* RESULTS */}
        <main className="results-pane">

          {/* Loading */}
          {loading && (
            <div className="state-card">
              <div className="large-spinner" />
              <h3>Finding your matches</h3>
              <p>Computing TF-IDF vectors and cosine similarities across 70 internships...</p>
            </div>
          )}

          {/* Empty */}
          {!loading && !searched && (
            <div className="state-card">
              <div className="state-icon">🎯</div>
              <h3>Ready to match</h3>
              <p>Fill in your profile on the left and click <strong>Find Internships</strong> to see your ranked recommendations.</p>
            </div>
          )}

          {/* No results */}
          {!loading && searched && recs.length===0 && !error && (
            <div className="state-card">
              <div className="state-icon">🔍</div>
              <h3>No matches found</h3>
              <p>Try broadening your skills or choosing "All Sectors" to see more results.</p>
            </div>
          )}

          {/* Results */}
          {!loading && recs.length > 0 && (<>

            {/* Learn These First */}
            {skillsToLearn.length > 0 && (
              <div className="learn-section">
                <div className="section-head">
                  <div className="section-head-left">
                    <h2>⚡ Learn these first</h2>
                    <p>Top missing skills weighted by match score across your recommended roles</p>
                  </div>
                  <span className="count-tag">{skillsToLearn.length} Priority Skills</span>
                </div>
                <div className="skills-bar-grid">
                  {skillsToLearn.map((item, i) => {
                    const maxW = skillsToLearn[0]?.weight || 1
                    const pct = Math.min(100, Math.max(10, Math.round((item.weight/maxW)*100)))
                    return (
                      <div key={item.skill||i} className="skill-bar-card">
                        <div className="skill-bar-top">
                          <span className="skill-name">{fmtSkill(item.skill)}</span>
                          <span className="skill-weight">w {item.weight.toFixed(2)}</span>
                        </div>
                        <div className="bar-track">
                          <div className="bar-fill" style={{ width:`${pct}%` }} />
                        </div>
                        <div className="skill-bar-meta">
                          <span>Needed in <strong>{item.needed_in}</strong>/{item.out_of} roles</span>
                          <span>{Math.round((item.needed_in/item.out_of)*100)}%</span>
                        </div>
                      </div>
                    )
                  })}
                </div>
              </div>
            )}

            {/* Almost Ready */}
            {almostReady.length > 0 && (
              <div className="almost-section">
                <div className="section-head">
                  <div className="section-head-left">
                    <h2>🏁 Almost ready</h2>
                    <p>You're 1–2 skills away from qualifying for these roles</p>
                  </div>
                  <span className="count-tag">{almostReady.length} Roles</span>
                </div>
                <div className="almost-grid">
                  {almostReady.map(item => {
                    const full = recs.find(r => r.id === item.id)
                    return (
                      <div key={item.id} className="almost-card">
                        <div className="almost-card-top">
                          <div>
                            <span className="almost-id">{item.id}</span>
                            <div className="almost-title">{item.title}</div>
                            {full?.company && <div className="almost-company">🏢 {full.company}{full.location ? ` · 📍 ${full.location}` : ''}</div>}
                          </div>
                          {full?.score && <span className="almost-score">{(full.score*100).toFixed(1)}%</span>}
                        </div>
                        <div className="almost-divider" />
                        <div>
                          {item.missing?.length > 0 ? (<>
                            <div className="missing-label">Missing skills</div>
                            <div className="missing-chips">
                              {item.missing.map(sk => (
                                <span key={sk} className="missing-chip">⚠️ {fmtSkill(sk)}</span>
                              ))}
                            </div>
                          </>) : (
                            <span className="qualified-chip">✅ Fully Qualified!</span>
                          )}
                        </div>
                      </div>
                    )
                  })}
                </div>
              </div>
            )}

            {/* All Recommendations */}
            <div>
              <div className="section-head">
                <div className="section-head-left">
                  <h2>Ranked Recommendations</h2>
                  <p>Sorted by cosine similarity to your profile</p>
                </div>
                <span className="count-tag">Top {recs.length} matches</span>
              </div>
              <div className="recs-section">
                {recs.map((item, idx) => {
                  const pct = Math.min(100, item.score * 100)
                  const col = scoreColor(item.score)
                  const skills = item.skills ? item.skills.split(',').map(s=>s.trim()).filter(Boolean) : []
                  return (
                    <article key={item.id} className="rec-card">
                      <div className="rec-top">
                        <div className="rec-left">
                          <span className="rank-num">#{idx+1}</span>
                          <div>
                            <div className="rec-title">{item.title}</div>
                            <div className="rec-company">{item.company}</div>
                          </div>
                        </div>
                        <div className="score-block">
                          <div className="score-pct" style={{ color: col }}>{(item.score*100).toFixed(1)}%</div>
                          <div className="score-lbl">Match</div>
                        </div>
                      </div>

                      <div className="score-bar">
                        <div className="score-bar-fill" style={{ width:`${Math.max(pct,4)}%`, backgroundColor:col }} />
                      </div>

                      <div className="rec-meta">
                        <span className="meta-pill pill-sector">🏢 {item.sector}</span>
                        <span className="meta-pill pill-location">📍 {item.location}</span>
                      </div>

                      {item.description && <p className="rec-desc">{item.description}</p>}

                      {skills.length > 0 && (
                        <div className="rec-skills">
                          <span className="skills-lbl">Skills:</span>
                          {skills.map((s,i) => <span key={i} className="skill-tag">{s}</span>)}
                        </div>
                      )}
                    </article>
                  )
                })}
              </div>
            </div>
          </>)}
        </main>
      </div>

      {/* FOOTER */}
      <footer className="app-footer">
        <div className="footer-brand">🎯 PM Internship Recommender</div>
        <div className="footer-links">
          <a href="http://localhost:5000/api/health" target="_blank" rel="noreferrer">API Health</a>
          <a href="https://github.com/nandkishorrelekar/mini-project" target="_blank" rel="noreferrer">GitHub</a>
          <a href="/dashboard.html">Dashboard</a>
        </div>
        <span>Built with Python · Flask · React · scikit-learn</span>
      </footer>
    </div>
  )
}

export default App
