import streamlit as st
import re, os, glob

st.set_page_config(page_title="Student Companion - JNTUH", page_icon="🎓", layout="centered")

# --- DESIGN ---
st.markdown("""
<style>
.stApp { background: linear-gradient(180deg, #e3f2fd 0%, #ffffff 100%); }
.main-title {
    background: linear-gradient(90deg, #0d47a1, #1565c0);
    color: white; padding: 20px; border-radius: 15px;
    text-align: center; font-size: 32px; font-weight: bold;
    box-shadow: 0 4px 15px rgba(0,0,0,0.2);
}
.subtitle { text-align: center; color: #555; font-size: 16px; margin-top: 10px; }
div.stButton > button {
    background: #1565c0; color: white; border-radius: 25px;
    padding: 10px 30px; font-size: 18px; font-weight: bold; width: 100%;
}
div.stButton > button:hover { background: #0d47a1; color: white; }
.answer-box {
    background: white; padding: 18px; border-radius: 12px;
    border-left: 6px solid #1565c0; box-shadow: 0 2px 10px rgba(0,0,0,0.1);
    font-size: 18px; color: #222;
}
.quick-btn { text-align: center; color: #777; font-size: 14px; }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title">🎓 JNTUH Student Companion</div>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Jawaharlal Nehru Technological University Hyderabad<br>Ask anything about JNTUH!</p>', unsafe_allow_html=True)
st.markdown("---")

# --- DATA ---
lines = []
found = ""
for p in ["college_data.txt", "./college_data.txt", "../college_data.txt"]:
    if os.path.exists(p):
        found = p; break
if not found:
    f2 = glob.glob("**/college_data.txt", recursive=True)
    if f2: found = f2[0]
if found:
    with open(found, "r", encoding="utf-8") as f:
        lines = [l.strip() for l in f if l.strip()]

def words(s): return set(re.findall(r"[a-z0-9]+", s.lower()))

# Quick buttons
col1, col2, col3, col4 = st.columns(4)
if col1.button("🏠 Hostel Fee"): st.session_state.q = "hostel fee"
if col2.button("💼 Placement"): st.session_state.q = "placement"
if col3.button("🚌 Bus Fee"): st.session_state.q = "bus fee"
if col4.button("📚 Library"): st.session_state.q = "library timings"

q = st.text_input("Type your question here:", value=st.session_state.get("q",""))

if st.button("Ask ✨") and q:
    qw = words(q)
    best, best_score = None, 0
    for line in lines:
        score = len(qw & words(line))
        if score > best_score:
            best_score, best = score, line
    if best and best_score > 0:
        st.markdown(f'<div class="answer-box">✅ {best}</div>', unsafe_allow_html=True)
    else:
        st.warning("Sorry, I don't have information about that. Please try asking in a different way.")

st.markdown("---")
st.markdown('<p class="quick-btn">Made for JNTUH Students ❤️ | www.jntuh.ac.in</p>', unsafe_allow_html=True)
