import random
import streamlit as st

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Rock · Paper · Scissors",
    page_icon="✊",
    layout="centered",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@700;800&family=DM+Sans:wght@400;500&display=swap');

/* ── Reset & base ── */
html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    background-color: #0d0d0d;
    color: #f0ede6;
}
.stApp { background: #0d0d0d; }

/* ── Hide default Streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding-top: 2.5rem; max-width: 680px; }

/* ── Title ── */
.game-title {
    font-family: 'Syne', sans-serif;
    font-size: 3rem;
    font-weight: 800;
    letter-spacing: -1px;
    text-align: center;
    line-height: 1;
    margin-bottom: 0.2rem;
}
.game-title span { color: #f5c518; }
.sub { text-align: center; color: #888; font-size: 0.9rem; margin-bottom: 2rem; }

/* ── Scoreboard ── */
.scoreboard {
    display: flex;
    justify-content: center;
    gap: 2rem;
    margin-bottom: 2rem;
}
.score-card {
    background: #1a1a1a;
    border: 1px solid #2a2a2a;
    border-radius: 16px;
    padding: 1.2rem 2rem;
    text-align: center;
    min-width: 120px;
}
.score-label { font-size: 0.75rem; text-transform: uppercase; letter-spacing: 2px; color: #666; }
.score-value {
    font-family: 'Syne', sans-serif;
    font-size: 2.8rem;
    font-weight: 800;
    line-height: 1.1;
}
.score-you  { color: #f5c518; }
.score-cpu  { color: #e05a5a; }
.score-ties { color: #888; }

/* ── Choice buttons ── */
.stButton > button {
    width: 100%;
    background: #1a1a1a !important;
    border: 2px solid #2a2a2a !important;
    border-radius: 20px !important;
    color: #f0ede6 !important;
    font-family: 'Syne', sans-serif !important;
    font-size: 1.6rem !important;
    font-weight: 700 !important;
    padding: 1.4rem 0.5rem !important;
    transition: all 0.18s ease !important;
    cursor: pointer !important;
}
.stButton > button:hover {
    background: #252525 !important;
    border-color: #f5c518 !important;
    transform: translateY(-3px) !important;
    box-shadow: 0 8px 24px rgba(245,197,24,0.18) !important;
    color: #f5c518 !important;
}
.stButton > button:active { transform: translateY(0px) !important; }

/* ── Result banner ── */
.result-banner {
    border-radius: 20px;
    padding: 1.5rem 2rem;
    text-align: center;
    margin-bottom: 1.5rem;
    animation: popIn 0.35s cubic-bezier(.175,.885,.32,1.275);
}
@keyframes popIn {
    from { transform: scale(0.85); opacity: 0; }
    to   { transform: scale(1);    opacity: 1; }
}
.banner-win  { background: linear-gradient(135deg,#1e2a10,#2a3d12); border: 1.5px solid #7dcf3a; }
.banner-lose { background: linear-gradient(135deg,#2a1010,#3d1212); border: 1.5px solid #e05a5a; }
.banner-tie  { background: linear-gradient(135deg,#1a1a1a,#222);    border: 1.5px solid #555; }
.banner-emoji { font-size: 3rem; margin-bottom: 0.3rem; }
.banner-title {
    font-family: 'Syne', sans-serif;
    font-size: 1.6rem;
    font-weight: 800;
    letter-spacing: -0.5px;
}
.banner-sub { font-size: 0.9rem; color: #aaa; margin-top: 0.3rem; }

/* ── Versus row ── */
.versus-row {
    display: flex;
    justify-content: center;
    align-items: center;
    gap: 1rem;
    background: #141414;
    border-radius: 16px;
    padding: 1rem 1.5rem;
    margin-bottom: 1.5rem;
    font-size: 0.82rem;
    color: #666;
    text-transform: uppercase;
    letter-spacing: 1.5px;
}
.versus-choice {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 0.2rem;
}
.versus-emoji { font-size: 2.5rem; }
.versus-label { font-size: 0.72rem; color: #555; letter-spacing: 1px; }
.vs-badge {
    font-family: 'Syne', sans-serif;
    font-size: 1rem;
    font-weight: 800;
    color: #333;
}

/* ── Reset button ── */
.reset-btn > button {
    background: transparent !important;
    border: 1.5px solid #2a2a2a !important;
    color: #555 !important;
    font-size: 0.8rem !important;
    font-family: 'DM Sans', sans-serif !important;
    font-weight: 500 !important;
    padding: 0.5rem 1.2rem !important;
    border-radius: 999px !important;
    letter-spacing: 0.5px !important;
}
.reset-btn > button:hover {
    border-color: #555 !important;
    color: #aaa !important;
    background: transparent !important;
    transform: none !important;
    box-shadow: none !important;
}

/* ── Footer ── */
.game-footer { text-align: center; color: #333; font-size: 0.75rem; margin-top: 2.5rem; }
</style>
""", unsafe_allow_html=True)

# ── Session state ─────────────────────────────────────────────────────────────
if "human_score" not in st.session_state:
    st.session_state.human_score = 0
if "cpu_score" not in st.session_state:
    st.session_state.cpu_score = 0
if "ties" not in st.session_state:
    st.session_state.ties = 0
if "last_result" not in st.session_state:
    st.session_state.last_result = None   # dict with keys: human, cpu, outcome

# ── Emoji map ─────────────────────────────────────────────────────────────────
EMOJI = {"Rock": "✊", "Paper": "✋", "Scissors": "✌️"}
OPTIONS = ["Rock", "Paper", "Scissors"]

def resolve(human: str, cpu: str) -> str:
    if human == cpu:
        return "tie"
    wins = {("Rock","Scissors"), ("Scissors","Paper"), ("Paper","Rock")}
    return "win" if (human, cpu) in wins else "lose"

# ── Title ─────────────────────────────────────────────────────────────────────
st.markdown('<div class="game-title">ROCK <span>·</span> PAPER <span>·</span> SCISSORS</div>', unsafe_allow_html=True)
st.markdown('<div class="sub">First to beat the machine — every throw counts.</div>', unsafe_allow_html=True)

# ── Scoreboard ────────────────────────────────────────────────────────────────
st.markdown(f"""
<div class="scoreboard">
  <div class="score-card">
    <div class="score-label">You</div>
    <div class="score-value score-you">{st.session_state.human_score}</div>
  </div>
  <div class="score-card">
    <div class="score-label">Ties</div>
    <div class="score-value score-ties">{st.session_state.ties}</div>
  </div>
  <div class="score-card">
    <div class="score-label">CPU</div>
    <div class="score-value score-cpu">{st.session_state.cpu_score}</div>
  </div>
</div>
""", unsafe_allow_html=True)

# ── Choice buttons ────────────────────────────────────────────────────────────
st.markdown("##### Make your move")
col1, col2, col3 = st.columns(3)

choice = None
with col1:
    if st.button(f"{EMOJI['Rock']}\nRock"):
        choice = "Rock"
with col2:
    if st.button(f"{EMOJI['Paper']}\nPaper"):
        choice = "Paper"
with col3:
    if st.button(f"{EMOJI['Scissors']}\nScissors"):
        choice = "Scissors"

# ── Game logic ────────────────────────────────────────────────────────────────
if choice:
    cpu = random.choice(OPTIONS)
    outcome = resolve(choice, cpu)
    if outcome == "win":
        st.session_state.human_score += 1
    elif outcome == "lose":
        st.session_state.cpu_score += 1
    else:
        st.session_state.ties += 1
    st.session_state.last_result = {"human": choice, "cpu": cpu, "outcome": outcome}

# ── Result display ────────────────────────────────────────────────────────────
if st.session_state.last_result:
    r = st.session_state.last_result
    h, c, o = r["human"], r["cpu"], r["outcome"]

    if o == "win":
        banner_class = "banner-win"
        emoji, title, sub = "🏆", "You Win!", f"{h} beats {c}"
    elif o == "lose":
        banner_class = "banner-lose"
        emoji, title, sub = "💀", "CPU Wins!", f"{c} beats {h}"
    else:
        banner_class = "banner-tie"
        emoji, title, sub = "🤝", "It's a Tie!", f"Both chose {h}"

    st.markdown(f"""
    <div class="result-banner {banner_class}">
      <div class="banner-emoji">{emoji}</div>
      <div class="banner-title">{title}</div>
      <div class="banner-sub">{sub}</div>
    </div>
    <div class="versus-row">
      <div class="versus-choice">
        <div class="versus-emoji">{EMOJI[h]}</div>
        <div class="versus-label">You · {h}</div>
      </div>
      <div class="vs-badge">VS</div>
      <div class="versus-choice">
        <div class="versus-emoji">{EMOJI[c]}</div>
        <div class="versus-label">CPU · {c}</div>
      </div>
    </div>
    """, unsafe_allow_html=True)

# ── Reset ─────────────────────────────────────────────────────────────────────
_, mid, _ = st.columns([2, 1, 2])
with mid:
    st.markdown('<div class="reset-btn">', unsafe_allow_html=True)
    if st.button("Reset Scores"):
        st.session_state.human_score = 0
        st.session_state.cpu_score = 0
        st.session_state.ties = 0
        st.session_state.last_result = None
        st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown('<div class="game-footer">Built with Streamlit · Python</div>', unsafe_allow_html=True)