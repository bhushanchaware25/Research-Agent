import streamlit as st
from research_agent.workflow import build_workflow

# ─────────────────────────────────────────────
#  PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Research Agent",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────
#  CUSTOM CSS
# ─────────────────────────────────────────────
st.markdown("""
<style>
/* ── Import Google Font ── */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

/* ── Hide default Streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }

/* ── Page background ── */
.stApp {
    background: linear-gradient(135deg, #0f0f1a 0%, #1a1a2e 50%, #16213e 100%);
    min-height: 100vh;
}

/* ── Hero header ── */
.hero {
    text-align: center;
    padding: 2.5rem 1rem 1.5rem;
}
.hero h1 {
    font-size: 2.8rem;
    font-weight: 700;
    background: linear-gradient(90deg, #a78bfa, #60a5fa, #34d399);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin-bottom: 0.4rem;
    letter-spacing: -0.5px;
}
.hero p {
    color: #94a3b8;
    font-size: 1rem;
    font-weight: 400;
    margin: 0;
}

/* ── Query card ── */
.query-card {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(167,139,250,0.25);
    border-radius: 16px;
    padding: 1.8rem;
    backdrop-filter: blur(10px);
    margin-bottom: 1.5rem;
}

/* ── Text area ── */
.stTextArea textarea {
    background: rgba(255,255,255,0.06) !important;
    border: 1px solid rgba(167,139,250,0.3) !important;
    border-radius: 10px !important;
    color: #e2e8f0 !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 0.95rem !important;
    resize: vertical !important;
}
.stTextArea textarea:focus {
    border-color: #a78bfa !important;
    box-shadow: 0 0 0 2px rgba(167,139,250,0.2) !important;
}
.stTextArea label {
    color: #cbd5e1 !important;
    font-weight: 500 !important;
    font-size: 0.9rem !important;
}

/* ── Primary button ── */
.stButton > button[kind="primary"] {
    background: linear-gradient(135deg, #7c3aed, #4f46e5) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 0.65rem 2rem !important;
    font-weight: 600 !important;
    font-size: 0.95rem !important;
    width: 100% !important;
    transition: all 0.2s ease !important;
    box-shadow: 0 4px 15px rgba(124,58,237,0.35) !important;
}
.stButton > button[kind="primary"]:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 6px 20px rgba(124,58,237,0.5) !important;
}

/* ── Pipeline step badges ── */
.step-badge {
    display: inline-flex;
    align-items: center;
    gap: 0.5rem;
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(255,255,255,0.1);
    border-radius: 8px;
    padding: 0.5rem 1rem;
    margin: 0.3rem 0;
    color: #e2e8f0;
    font-size: 0.88rem;
    width: 100%;
}
.step-badge.active {
    border-color: rgba(167,139,250,0.5);
    background: rgba(167,139,250,0.08);
    color: #a78bfa;
}
.step-badge.done {
    border-color: rgba(52,211,153,0.4);
    background: rgba(52,211,153,0.06);
    color: #34d399;
}
.step-badge.gap {
    border-color: rgba(251,191,36,0.4);
    background: rgba(251,191,36,0.06);
    color: #fbbf24;
}

/* ── Metric cards ── */
.metrics-row {
    display: flex;
    gap: 1rem;
    margin: 1.2rem 0;
}
.metric-card {
    flex: 1;
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 12px;
    padding: 1rem 1.2rem;
    text-align: center;
}
.metric-card .value {
    font-size: 2rem;
    font-weight: 700;
    color: #a78bfa;
    line-height: 1;
}
.metric-card .label {
    font-size: 0.78rem;
    color: #64748b;
    margin-top: 0.3rem;
    text-transform: uppercase;
    letter-spacing: 0.05em;
}

/* ── Report container ── */
.report-container {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 16px;
    padding: 2rem 2.5rem;
    margin-top: 1.5rem;
}

/* ── Download button ── */
.stDownloadButton > button {
    background: rgba(52,211,153,0.12) !important;
    border: 1px solid rgba(52,211,153,0.35) !important;
    color: #34d399 !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
    padding: 0.5rem 1.5rem !important;
    transition: all 0.2s ease !important;
}
.stDownloadButton > button:hover {
    background: rgba(52,211,153,0.2) !important;
    box-shadow: 0 4px 12px rgba(52,211,153,0.2) !important;
}

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: rgba(15,15,26,0.95) !important;
    border-right: 1px solid rgba(255,255,255,0.06) !important;
}
[data-testid="stSidebar"] .stMarkdown p,
[data-testid="stSidebar"] .stMarkdown li {
    color: #94a3b8 !important;
    font-size: 0.88rem !important;
}
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #e2e8f0 !important;
}

/* ── Pipeline flow diagram in sidebar ── */
.pipeline-step {
    display: flex;
    align-items: flex-start;
    gap: 0.8rem;
    padding: 0.55rem 0;
}
.pipeline-icon {
    font-size: 1.1rem;
    min-width: 1.5rem;
    text-align: center;
}
.pipeline-text strong { color: #c4b5fd; }
.pipeline-text small { color: #64748b; display: block; font-size: 0.78rem; }
.pipeline-connector {
    margin-left: 0.7rem;
    color: #334155;
    font-size: 0.8rem;
    line-height: 0.5;
}

/* ── st.status override ── */
[data-testid="stStatusWidget"] {
    background: rgba(255,255,255,0.03) !important;
    border: 1px solid rgba(255,255,255,0.08) !important;
    border-radius: 12px !important;
}

/* ── Sub-question pills ── */
.sq-pill {
    display: inline-block;
    background: rgba(96,165,250,0.1);
    border: 1px solid rgba(96,165,250,0.25);
    border-radius: 20px;
    padding: 0.3rem 0.9rem;
    color: #93c5fd;
    font-size: 0.82rem;
    margin: 0.2rem 0.1rem;
}

/* ── Gap pills ── */
.gap-pill {
    display: inline-block;
    background: rgba(251,191,36,0.08);
    border: 1px solid rgba(251,191,36,0.25);
    border-radius: 20px;
    padding: 0.3rem 0.9rem;
    color: #fbbf24;
    font-size: 0.82rem;
    margin: 0.2rem 0.1rem;
}

/* ── Divider ── */
hr { border-color: rgba(255,255,255,0.07) !important; }
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
#  SIDEBAR
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🔬 Research Agent")
    st.markdown("<hr>", unsafe_allow_html=True)

    st.markdown("### How it works")
    steps = [
        ("🧠", "Planner", "Breaks query into focused sub-questions"),
        ("🔍", "Researcher", "Searches the web via Tavily for each sub-topic"),
        ("🧩", "Synthesizer", "Merges all findings into a coherent analysis"),
        ("🔎", "Critic", "Identifies gaps and scores completeness"),
        ("🔁", "Re-research", "Fills gaps if needed (up to N iterations)"),
        ("✍️", "Writer", "Writes a fully cited Markdown report"),
    ]
    for icon, name, desc in steps:
        st.markdown(f"""
        <div class="pipeline-step">
            <span class="pipeline-icon">{icon}</span>
            <div class="pipeline-text">
                <strong>{name}</strong>
                <small>{desc}</small>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<hr>", unsafe_allow_html=True)
    st.markdown("### Tech Stack")
    st.markdown("""
    <div style="color:#64748b; font-size:0.82rem; line-height:2">
    🔗 <b style="color:#c4b5fd">LangGraph</b> — Agent orchestration<br>
    🦜 <b style="color:#c4b5fd">LangChain</b> — LLM abstraction<br>
    🌐 <b style="color:#c4b5fd">Tavily</b> — Real-time web search<br>
    🤖 <b style="color:#c4b5fd">OpenRouter</b> — Multi-LLM API<br>
    📊 <b style="color:#c4b5fd">Pydantic</b> — Structured outputs
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<hr>", unsafe_allow_html=True)
    st.markdown("""
    <div style="color:#334155; font-size:0.75rem; text-align:center">
    MIT License · Open Source
    </div>
    """, unsafe_allow_html=True)


# ─────────────────────────────────────────────
#  HERO HEADER
# ─────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <h1>🔬 Autonomous Research Agent</h1>
    <p>Multi-agent AI pipeline · Self-critique loop · Fully cited reports</p>
</div>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
#  QUERY INPUT
# ─────────────────────────────────────────────
st.markdown('<div class="query-card">', unsafe_allow_html=True)

query = st.text_area(
    "Enter your research question",
    placeholder="e.g., What are the latest breakthroughs in large language models in 2025?",
    height=110,
    label_visibility="visible",
)

col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    run_btn = st.button("🚀 Start Research", type="primary", disabled=not query.strip())

st.markdown('</div>', unsafe_allow_html=True)

# Example queries
st.markdown("""
<div style="color:#475569; font-size:0.8rem; margin-top:-0.5rem; margin-bottom:1rem">
💡 Try: &nbsp;
<span style="color:#60a5fa">"Latest advances in quantum computing"</span> &nbsp;·&nbsp;
<span style="color:#60a5fa">"Electric vehicle battery technology trends"</span> &nbsp;·&nbsp;
<span style="color:#60a5fa">"State of AI agents in 2025"</span>
</div>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
#  RESEARCH PIPELINE
# ─────────────────────────────────────────────
if run_btn:
    st.markdown("<hr>", unsafe_allow_html=True)

    # --- Metrics placeholders ---
    metrics_placeholder = st.empty()
    metrics = {"sub_questions": 0, "sources": 0, "iterations": 0, "gaps": 0}

    def render_metrics():
        metrics_placeholder.markdown(f"""
        <div class="metrics-row">
            <div class="metric-card">
                <div class="value">{metrics['sub_questions']}</div>
                <div class="label">Sub-questions</div>
            </div>
            <div class="metric-card">
                <div class="value">{metrics['sources']}</div>
                <div class="label">Sources</div>
            </div>
            <div class="metric-card">
                <div class="value">{metrics['iterations']}</div>
                <div class="label">Iterations</div>
            </div>
            <div class="metric-card">
                <div class="value">{metrics['gaps']}</div>
                <div class="label">Gaps Found</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    render_metrics()

    # --- Pipeline status ---
    with st.status("⚡ Running research pipeline...", expanded=True) as status:
        try:
            workflow = build_workflow()
            initial_state = {
                "query": query,
                "sub_questions": [],
                "sources": [],
                "synthesis": "",
                "critique": {},
                "iteration": 0,
                "final_report": "",
            }

            final_state = initial_state.copy()

            for step in workflow.stream(initial_state, config={"recursion_limit": 50}):
                for node_name, node_output in step.items():
                    final_state.update(node_output)

                    if node_name == "planner":
                        sqs = node_output.get("sub_questions", [])
                        metrics["sub_questions"] = len(sqs)
                        render_metrics()
                        pills = "".join([f'<span class="sq-pill">{q[:70]}{"…" if len(q)>70 else ""}</span>' for q in sqs])
                        st.markdown(f"""
                        <div class="step-badge done">
                            🧠 &nbsp;<strong>Planner</strong> — Generated {len(sqs)} sub-questions<br>
                            <div style="margin-top:0.4rem">{pills}</div>
                        </div>
                        """, unsafe_allow_html=True)

                    elif node_name == "researcher":
                        srcs = node_output.get("sources", [])
                        metrics["sources"] = len(srcs)
                        render_metrics()
                        st.markdown(f"""
                        <div class="step-badge done">
                            🔍 &nbsp;<strong>Researcher</strong> — Collected <b>{len(srcs)}</b> sources total
                        </div>
                        """, unsafe_allow_html=True)

                    elif node_name == "synthesizer":
                        st.markdown("""
                        <div class="step-badge done">
                            🧩 &nbsp;<strong>Synthesizer</strong> — Findings merged into analysis
                        </div>
                        """, unsafe_allow_html=True)

                    elif node_name == "critic":
                        critique = node_output.get("critique", {})
                        is_complete = critique.get("is_complete", True)
                        gaps = critique.get("gaps", [])
                        metrics["gaps"] = len(gaps)
                        metrics["iterations"] = node_output.get("iteration", metrics["iterations"])
                        render_metrics()
                        gap_color = "gap" if gaps else "done"
                        gap_pills = "".join([f'<span class="gap-pill">{g[:60]}{"…" if len(g)>60 else ""}</span>' for g in gaps])
                        gap_section = f"<div style='margin-top:0.4rem'>{gap_pills}</div>" if gaps else ""
                        st.markdown(f"""
                        <div class="step-badge {gap_color}">
                            🔎 &nbsp;<strong>Critic</strong> — Complete: <b>{"Yes" if is_complete else "No"}</b> · Gaps: <b>{len(gaps)}</b>
                            {gap_section}
                        </div>
                        """, unsafe_allow_html=True)

                    elif node_name == "writer":
                        st.markdown("""
                        <div class="step-badge done">
                            ✍️ &nbsp;<strong>Writer</strong> — Final report generated
                        </div>
                        """, unsafe_allow_html=True)

            status.update(label="✅ Research complete!", state="complete")

        except Exception as e:
            status.update(label="❌ Research failed", state="error")
            st.error(f"**Error:** {e}")
            st.stop()

    # ─────────────────────────────────────────
    #  FINAL REPORT
    # ─────────────────────────────────────────
    final_report = final_state.get("final_report", "")
    if final_report:
        st.markdown("<hr>", unsafe_allow_html=True)

        col_title, col_btn = st.columns([4, 1])
        with col_title:
            st.markdown("## 📄 Research Report")
        with col_btn:
            st.download_button(
                label="⬇️ Download .md",
                data=final_report,
                file_name="research_report.md",
                mime="text/markdown",
            )

        st.markdown('<div class="report-container">', unsafe_allow_html=True)
        st.markdown(final_report)
        st.markdown('</div>', unsafe_allow_html=True)
    else:
        st.warning("No report was generated. Please try again.")