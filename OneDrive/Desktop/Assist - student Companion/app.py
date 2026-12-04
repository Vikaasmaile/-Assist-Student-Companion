import streamlit as st
import re, os, glob

st.set_page_config(page_title="JNTUH Student Companion", page_icon="🎓", layout="centered")

# --- DESIGN ---
st.markdown("""
<style>
.stApp { background: linear-gradient(180deg, #e3f2fd 0%, #ffffff 100%); }
.main-title { background: linear-gradient(90deg, #0d47a1, #1565c0); color: white; padding: 20px; border-radius: 15px; text-align: center; font-size: 32px; font-weight: bold; box-shadow: 0 4px 15px rgba(0,0,0,0.2); }
.subtitle { text-align: center; color: #555; font-size: 16px; margin-top: 10px; }
div.stButton > button { background: #1565c0; color: white; border-radius: 25px; padding: 10px 30px; font-size: 18px; font-weight: bold; width: 100%; }
div.stButton > button:hover { background: #0d47a1; color: white; }
.answer-box { background: white; padding: 18px; border-radius: 12px; border-left: 6px solid #1565c0; box-shadow: 0 2px 10px rgba(0,0,0,0.1); font-size: 18px; color: #222; }
.login-box { background: white; padding: 25px; border-radius: 15px; box-shadow: 0 4px 15px rgba(0,0,0,0.1); }
</style>
""", unsafe_allow_html=True)

# --- LOGIN ---
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    st.markdown('<div class="main-title">🎓 JNTUH Student Login</div>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Please login to continue</p>', unsafe_allow_html=True)
    st.markdown('<div class="login-box">', unsafe_allow_html=True)
    sid = st.text_input("Student ID:")
    pwd = st.text_input("Password:", type="password")
    if st.button("Login 🔓"):
        # Demo logins - nuvvu marchukovachu
        users = {
            "JNTUH001": "1234",
            "JNTUH002": "1234",
            "student": "1234",
            "admin": "admin123"
        }
        if sid in users and users[sid] == pwd:
            st.session_state.logged_in = True
            st.session_state.student_id = sid
            st.rerun()
        else:
            st.error("Wrong Student ID or Password! Try JNTUH001 / 1234")
    st.markdown('</div>', unsafe_allow_html=True)
    st.info("Demo Login: ID = JNTUH001 , Password = 1234")
    st.stop()

# --- AFTER LOGIN - MAIN APP ---
st.markdown('<div class="main-title">🎓 JNTUH Student Companion</div>', unsafe_allow_html=True)
st.markdown(f'<p class="subtitle">Welcome, {st.session_state.student_id} 👋<br>Ask anything about JNTUH!</p>', unsafe_allow_html=True)

if st.button("Logout"):
    st.session_state.logged_in = False
    st.rerun()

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

q = st.text_input("Type your question here:")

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
        st.warning("Sorry, I don't have information about that.")

st.markdown("---")
st.markdown("### 📋 What can you ask?")
st.markdown("""
- What is hostel fee? | 2 sharing fee? | 3 sharing fee?
- What is food menu? | Sunday special?
- What is canteen price? | Library timings?
""")
