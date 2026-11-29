"""
PM Internship Recommender — Streamlit Cloud App
Calls engine.py directly (no Flask needed).
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "backend"))

import streamlit as st
from engine import recommend, compute_skills_gap, _default_engine

# ── Page config ──────────────────────────────────────────────
st.set_page_config(
    page_title="PM Internship Recommender",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS (dashboard-style) ─────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

/* Hide default Streamlit chrome */
#MainMenu { visibility: hidden; }
footer    { visibility: hidden; }
header    { visibility: hidden; }

/* Hero */
.hero-wrap {
    background: #0a0a0a;
    border-radius: 16px;
    padding: 40px 44px;
    margin-bottom: 28px;
    color: white;
}
.hero-eyebrow {
    font-size: 11px; font-weight: 700;
    letter-spacing: 1.4px; text-transform: uppercase;
    color: #60a5fa; margin-bottom: 12px;
}
.hero-title {
    font-size: 42px; font-weight: 900;
    letter-spacing: -2px; line-height: 1.08;
    margin-bottom: 10px;
}
.hero-title span { color: #60a5fa; }
.hero-sub {
    font-size: 14px; color: rgba(255,255,255,0.5);
    max-width: 540px; line-height: 1.65;
}

/* Stat row */
.stat-row { display:flex; gap:0; margin-top:28px; border:1px solid rgba(255,255,255,0.1); border-radius:10px; overflow:hidden; }
.stat-cell { flex:1; padding:18px 22px; border-right:1px solid rgba(255,255,255,0.08); }
.stat-cell:last-child { border-right:none; }
.stat-num  { font-size:28px; font-weight:900; letter-spacing:-1.5px; color:white; }
.stat-lbl  { font-size:11px; color:rgba(255,255,255,0.35); font-weight:500; margin-top:2px; }

/* Result card */
.rec-card {
    border:1px solid #e8e8e8; border-radius:12px;
    padding:20px 22px; margin-bottom:12px;
    background:white;
}
.rec-top { display:flex; justify-content:space-between; align-items:flex-start; }
.rank-box {
    min-width:28px; height:28px;
    background:#0a0a0a; color:white;
    border-radius:6px; font-size:11px; font-weight:900;
    display:inline-flex; align-items:center; justify-content:center;
    margin-right:10px;
}
.rec-title { font-size:15px; font-weight:800; letter-spacing:-0.3px; }
.rec-company { font-size:12px; color:#737373; margin-top:2px; }
.score-num { font-size:20px; font-weight:900; }
.score-lbl { font-size:10px; color:#9a9a9a; font-weight:700; letter-spacing:.8px; text-transform:uppercase; }
.bar-wrap { height:4px; background:#f0f0f0; border-radius:99px; margin:12px 0 10px; overflow:hidden; }
.bar-fill { height:100%; border-radius:99px; }
.meta-row { display:flex; gap:6px; flex-wrap:wrap; margin-bottom:8px; }
.pill {
    font-size:11px; font-weight:600;
    padding:3px 10px; border-radius:20px;
}
.pill-blue  { background:#dbeafe; color:#2563eb; border:1px solid #bfdbfe; }
.pill-gray  { background:#f5f5f5; color:#404040; border:1px solid #e8e8e8; }
.desc-text  { font-size:12px; color:#737373; line-height:1.6; margin-bottom:8px; }
.skills-row { display:flex; flex-wrap:wrap; gap:5px; }
.skill-tag  { font-size:11px; background:#f5f5f5; color:#404040; border:1px solid #e8e8e8; padding:2px 8px; border-radius:4px; }

/* Learn section */
.learn-wrap {
    border:1px solid #e8e8e8; border-top:3px solid #2563eb;
    border-radius:12px; padding:22px; margin-bottom:16px;
}
.section-title { font-size:16px; font-weight:900; letter-spacing:-0.4px; margin-bottom:4px; }
.section-sub   { font-size:12px; color:#737373; margin-bottom:16px; }
.sbar-grid { display:grid; grid-template-columns:repeat(auto-fill,minmax(190px,1fr)); gap:10px; }
.sbar-card {
    border:1px solid #e8e8e8; border-radius:8px;
    padding:12px 14px; background:#fafafa;
}
.sbar-top { display:flex; justify-content:space-between; align-items:center; margin-bottom:8px; }
.sbar-name { font-size:13px; font-weight:700; }
.sbar-weight { font-size:11px; font-weight:700; background:#dbeafe; color:#2563eb; padding:2px 7px; border-radius:4px; }
.sbar-meta { font-size:11px; color:#9a9a9a; display:flex; justify-content:space-between; margin-top:6px; }

/* Almost ready */
.almost-wrap {
    border:1px solid #e8e8e8; border-top:3px solid #ea580c;
    border-radius:12px; padding:22px; margin-bottom:16px;
}
.almost-grid { display:grid; grid-template-columns:repeat(auto-fill,minmax(240px,1fr)); gap:10px; }
.almost-card {
    border:1px solid #e8e8e8; border-radius:8px;
    padding:14px 16px; background:white;
}
.almost-id   { font-size:10px; font-weight:700; color:#9a9a9a; background:#f5f5f5; padding:2px 7px; border-radius:4px; display:inline-block; margin-bottom:5px; }
.almost-title  { font-size:13px; font-weight:800; letter-spacing:-0.2px; }
.almost-co   { font-size:11px; color:#9a9a9a; margin-top:2px; margin-bottom:8px; }
.almost-score  { font-size:12px; font-weight:800; color:#2563eb; }
.miss-label  { font-size:10px; font-weight:700; letter-spacing:.8px; text-transform:uppercase; color:#9a9a9a; margin-bottom:6px; }
.miss-chip   {
    display:inline-flex; align-items:center; gap:4px;
    background:#fef2f2; color:#dc2626; border:1px solid #fecaca;
    font-size:11px; font-weight:700; padding:3px 9px; border-radius:20px; margin:2px;
}
.ok-chip {
    display:inline-flex; align-items:center; gap:4px;
    background:#dcfce7; color:#16a34a;
    font-size:11px; font-weight:700; padding:3px 9px; border-radius:20px;
}

/* Sidebar */
.sidebar-eyebrow {
    font-size:11px; font-weight:700; letter-spacing:1.2px;
    text-transform:uppercase; color:#9a9a9a; margin-bottom:16px;
}
</style>
""", unsafe_allow_html=True)

# ── Helpers ──────────────────────────────────────────────────
SAMPLE_PROFILES = {
    "AI & Data Science": {
        "education": "B.Tech in Artificial Intelligence & Data Science",
        "skills": "Python, Machine Learning, Scikit-learn, Pandas, TensorFlow",
        "interests": "Predictive modeling, neural networks, computer vision",
        "sector": "Data Science and AI",
        "location": "Bengaluru",
    },
    "Mechanical": {
        "education": "Diploma in Mechanical Engineering",
        "skills": "AutoCAD, SolidWorks, GD&T, CNC Milling, Lean Manufacturing",
        "interests": "CAD modeling, manufacturing processes, quality control",
        "sector": "Manufacturing and Mechanical",
        "location": "Ahmedabad",
    },
    "Commerce & Finance": {
        "education": "Bachelor of Commerce (B.Com)",
        "skills": "Tally, GST, TDS, Bookkeeping, Financial Modeling, Advanced Excel",
        "interests": "Corporate taxation, statutory audit, banking operations",
        "sector": "Finance and Banking",
        "location": "Mumbai",
    },
}

SECTORS = sorted(set(d["sector"] for d in _default_engine.internships))

def score_color(s):
    p = s * 100
    if p >= 50: return "#16a34a"
    if p >= 30: return "#2563eb"
    if p >= 15: return "#f59e0b"
    return "#9a9a9a"

def fmt_skill(skill):
    upper = {"sql","aws","etl","gis","gst","tds","cad","gcp","nlp","api","bi",
             "crm","seo","sem","hr","qa","qc","ui","ux","fpga","arm","cnc"}
    return " ".join(
        w.upper() if w.lower().strip(".,") in upper
        else w.capitalize()
        for w in skill.split()
    )

# ── HERO ─────────────────────────────────────────────────────
st.markdown("""
<div class="hero-wrap">
  <div class="hero-eyebrow">🎓 AI-Powered Career Tool — B.Tech CSE Project</div>
  <div class="hero-title">Find the Right Internship.<br><span>Close the Skill Gap.</span></div>
  <div class="hero-sub">
    Enter your skills and education — get ranked internship matches, 
    learn what to pick up next, and see which roles you're almost qualified for.
  </div>
  <div class="stat-row">
    <div class="stat-cell"><div class="stat-num">70</div><div class="stat-lbl">Internship listings</div></div>
    <div class="stat-cell"><div class="stat-num">14</div><div class="stat-lbl">Industry sectors</div></div>
    <div class="stat-cell"><div class="stat-num">292</div><div class="stat-lbl">Unique skills tracked</div></div>
    <div class="stat-cell"><div class="stat-num">1.00</div><div class="stat-lbl">Precision@5 score</div></div>
  </div>
</div>
""", unsafe_allow_html=True)

# ── SIDEBAR ───────────────────────────────────────────────────
with st.sidebar:
    st.markdown('<div class="sidebar-eyebrow">— Candidate Profile</div>', unsafe_allow_html=True)

    # Quick autofill
    st.markdown("**Quick autofill**")
    sample_choice = st.selectbox("Load a sample profile", ["— choose —"] + list(SAMPLE_PROFILES.keys()), label_visibility="collapsed")

    defaults = {}
    if sample_choice != "— choose —":
        defaults = SAMPLE_PROFILES[sample_choice]

    # Form fields
    education = st.text_input(
        "Education ✱",
        value=defaults.get("education", ""),
        placeholder="e.g. B.Tech CSE, B.Com, Diploma Mechanical",
    )
    skills = st.text_area(
        "Skills ✱",
        value=defaults.get("skills", ""),
        placeholder="e.g. Python, SQL, React, AutoCAD, Tally, ML",
        height=90,
        help="Comma-separated works best",
    )
    interests = st.text_input(
        "Career Interests",
        value=defaults.get("interests", ""),
        placeholder="e.g. Web dev, predictive modeling, finance",
    )

    col1, col2 = st.columns(2)
    with col1:
        sector_opts = ["All Sectors"] + SECTORS
        default_sec = defaults.get("sector", "")
        sec_idx = sector_opts.index(default_sec) if default_sec in sector_opts else 0
        sector = st.selectbox("Sector", sector_opts, index=sec_idx)
    with col2:
        location = st.text_input("Location", value=defaults.get("location", ""), placeholder="e.g. Mumbai")

    top_n = st.radio("Results to show", [3, 5, 10], index=1, horizontal=True)

    st.markdown("---")
    submitted = st.button("🎯 Find Internships →", type="primary", use_container_width=True)

# ── MAIN: Results ─────────────────────────────────────────────
if not submitted:
    st.markdown("""
    <div style="border:1px solid #e8e8e8;border-radius:12px;padding:60px 40px;text-align:center;color:#737373;">
      <div style="font-size:40px;margin-bottom:16px;">🎯</div>
      <div style="font-size:18px;font-weight:800;color:#0a0a0a;margin-bottom:8px;">Ready to match</div>
      <div style="font-size:13px;max-width:360px;margin:0 auto;">
        Fill in your profile on the left and click <strong>Find Internships</strong>
        to see your ranked recommendations.
      </div>
    </div>
    """, unsafe_allow_html=True)
    st.stop()

# Validate
if not education.strip():
    st.error("⚠️  Education is required.")
    st.stop()
if not skills.strip():
    st.error("⚠️  Skills are required.")
    st.stop()

# Build profile
profile = {
    "education": education.strip(),
    "skills": skills.strip(),
    "interests": interests.strip(),
    "sector": "" if sector == "All Sectors" else sector,
    "location": location.strip(),
}

# Run engine
with st.spinner("Computing TF-IDF vectors and cosine similarities…"):
    results      = recommend(profile, top_n=int(top_n))
    skills_gap, almost = compute_skills_gap(profile["skills"], results)

if not results:
    st.warning("No matches found. Try broadening your skills or choosing All Sectors.")
    st.stop()

# ── Learn These First ──────────────────────────────────────
if skills_gap:
    max_w = skills_gap[0]["weight"] or 1
    bars_html = "".join(
        f"""
        <div class="sbar-card">
          <div class="sbar-top">
            <span class="sbar-name">{fmt_skill(item['skill'])}</span>
            <span class="sbar-weight">w {item['weight']:.2f}</span>
          </div>
          <div class="bar-wrap">
            <div class="bar-fill" style="width:{min(100,max(10,round(item['weight']/max_w*100)))}%;background:#2563eb;"></div>
          </div>
          <div class="sbar-meta">
            <span>Needed in <strong>{item['needed_in']}</strong>/{item['out_of']} roles</span>
            <span>{round(item['needed_in']/item['out_of']*100)}%</span>
          </div>
        </div>
        """
        for item in skills_gap
    )
    st.markdown(f"""
    <div class="learn-wrap">
      <div style="display:flex;justify-content:space-between;align-items:center;">
        <div>
          <div class="section-title">⚡ Learn these first</div>
          <div class="section-sub">Top missing skills weighted by match score across your recommended roles</div>
        </div>
        <span style="font-size:11px;font-weight:700;background:#f5f5f5;color:#737373;border:1px solid #e8e8e8;padding:4px 10px;border-radius:20px;">{len(skills_gap)} Priority Skills</span>
      </div>
      <div class="sbar-grid">{bars_html}</div>
    </div>
    """, unsafe_allow_html=True)

# ── Almost Ready ───────────────────────────────────────────
if almost:
    recs_map = {r["id"]: r for r in results}
    cards_html = ""
    for item in almost:
        full = recs_map.get(item["id"], {})
        score_str = f"{full.get('score', 0)*100:.1f}%" if full.get("score") else ""
        co_str = f"🏢 {full.get('company','')} · 📍 {full.get('location','')}" if full.get("company") else ""
        if item.get("missing"):
            chips = "".join(f'<span class="miss-chip">⚠️ {fmt_skill(sk)}</span>' for sk in item["missing"])
            miss_html = f'<div class="miss-label">Missing skills</div><div>{chips}</div>'
        else:
            miss_html = '<span class="ok-chip">✅ Fully Qualified!</span>'

        cards_html += f"""
        <div class="almost-card">
          <span class="almost-id">{item['id']}</span>
          <div class="almost-title">{item['title']}</div>
          <div class="almost-co">{co_str}</div>
          <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;">
            <span class="almost-score">{score_str}</span>
          </div>
          <div style="height:1px;background:#f0f0f0;margin-bottom:8px;"></div>
          {miss_html}
        </div>
        """

    st.markdown(f"""
    <div class="almost-wrap">
      <div style="display:flex;justify-content:space-between;align-items:center;">
        <div>
          <div class="section-title">🏁 Almost ready</div>
          <div class="section-sub">You're 1–2 skills away from qualifying for these roles</div>
        </div>
        <span style="font-size:11px;font-weight:700;background:#f5f5f5;color:#737373;border:1px solid #e8e8e8;padding:4px 10px;border-radius:20px;">{len(almost)} Roles</span>
      </div>
      <div class="almost-grid">{cards_html}</div>
    </div>
    """, unsafe_allow_html=True)

# ── Recommendations ────────────────────────────────────────
st.markdown(f"""
<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:16px;">
  <div>
    <div style="font-size:18px;font-weight:900;letter-spacing:-0.5px;">Ranked Recommendations</div>
    <div style="font-size:12px;color:#737373;">Sorted by cosine similarity to your profile</div>
  </div>
  <span style="font-size:11px;font-weight:700;background:#f5f5f5;color:#737373;border:1px solid #e8e8e8;padding:4px 10px;border-radius:20px;">Top {len(results)} matches</span>
</div>
""", unsafe_allow_html=True)

for idx, item in enumerate(results):
    pct   = min(100, item["score"] * 100)
    col   = score_color(item["score"])
    tags  = [s.strip() for s in item.get("skills","").split(",") if s.strip()]
    chips = "".join(f'<span class="skill-tag">{t}</span>' for t in tags)
    desc  = f'<div class="desc-text">{item.get("description","")}</div>' if item.get("description") else ""

    st.markdown(f"""
    <div class="rec-card">
      <div class="rec-top">
        <div style="display:flex;align-items:flex-start;">
          <span class="rank-box">#{idx+1}</span>
          <div>
            <div class="rec-title">{item['title']}</div>
            <div class="rec-company">{item.get('company','')}</div>
          </div>
        </div>
        <div style="text-align:right;">
          <div class="score-num" style="color:{col};">{pct:.1f}%</div>
          <div class="score-lbl">Match</div>
        </div>
      </div>
      <div class="bar-wrap">
        <div class="bar-fill" style="width:{max(pct,4)}%;background:{col};"></div>
      </div>
      <div class="meta-row">
        <span class="pill pill-blue">🏢 {item.get('sector','')}</span>
        <span class="pill pill-gray">📍 {item.get('location','')}</span>
      </div>
      {desc}
      <div class="skills-row">{chips}</div>
    </div>
    """, unsafe_allow_html=True)

# ── Footer ─────────────────────────────────────────────────
st.markdown("""
<div style="border-top:1px solid #e8e8e8;margin-top:40px;padding:20px 0;display:flex;justify-content:space-between;align-items:center;color:#9a9a9a;font-size:12px;">
  <strong style="color:#0a0a0a;font-size:13px;">🎯 PM Internship Recommender</strong>
  <span>Built with Python · scikit-learn · Streamlit</span>
  <span>Prototype using synthetic data.</span>
</div>
""", unsafe_allow_html=True)
