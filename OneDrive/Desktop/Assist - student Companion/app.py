import streamlit as st
import re, os, glob

st.set_page_config(page_title="JNTUH Companion", page_icon="🎓", layout="centered")

st.markdown("""
<style>
.stApp { background: linear-gradient(180deg, #e3f2fd 0%, #ffffff 100%); }
.main-title { background: linear-gradient(90deg, #0d47a1, #1565c0); color: white; padding: 20px; border-radius: 15px; text-align: center; font-size: 32px; font-weight: bold; }
.subtitle { text-align: center; color: #555; font-size: 16px; margin-top: 10px; }
div.stButton > button { background: #1565c0; color: white; border-radius: 25px; padding: 10px 30px; font-size: 18px; font-weight: bold; width: 100%; }
.answer-box { background: white; padding: 18px; border-radius: 12px; border-left: 6px solid #1565c0; font-size: 18px; }
</style>
""", unsafe_allow_html=True)

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# ---------- 1. LOGIN - STUDENT + STAFF ----------
if not st.session_state.logged_in:
    st.markdown('<div class="main-title">🎓 JNTUH Login</div>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Student / Staff Login</p>', unsafe_allow_html=True)
    role = st.selectbox("Login As:", ["Student", "Staff"])
    sid = st.text_input("ID:")
    pwd = st.text_input("Password:", type="password")
    if st.button("Login 🔓"):
        student_users = {"JNTUH001": "1234", "JNTUH002": "1234", "student": "1234"}
        staff_users = {"STAFF001": "staff123", "STAFF002": "staff123", "admin": "admin123"}
        ok = False
        if role == "Student" and sid in student_users and student_users[sid] == pwd:
            ok = True
        if role == "Staff" and sid in staff_users and staff_users[sid] == pwd:
            ok = True
        if ok:
            st.session_state.logged_in = True
            st.session_state.role = role
            st.session_state.user_id = sid
            st.rerun()
        else:
            st.error("Wrong ID or Password!")
    st.info("Student: JNTUH001 / 1234  |  Staff: STAFF001 / staff123")
    st.stop()

# ---------- 2. AFTER LOGIN ----------
st.markdown('<div class="main-title">🎓 JNTUH Companion</div>', unsafe_allow_html=True)
st.markdown(f'<p class="subtitle">Welcome, {st.session_state.role} - {st.session_state.user_id} 👋</p>', unsafe_allow_html=True)
if st.button("Logout"):
    st.session_state.logged_in = False
    st.rerun()
st.markdown("---")

# ---------- 3. DATA LOAD ----------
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

# ---------- 4. STAFF PANEL ----------
if st.session_state.role == "Staff":
    st.markdown("### 👩‍🏫 Staff Panel - Add New Info")
    new_q = st.text_input("Add New Line (Ex: JNTUH hostel wifi fees is 500):")
    if st.button("Add Data ➕"):
        if new_q and found:
            with open(found, "a", encoding="utf-8") as f:
                f.write("\n" + new_q)
            st.success("Added!")
            st.rerun()
    st.markdown("---")

# ---------- 5. ASK QUESTION ----------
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

# ---------- 6. OPENING TABLE + STAFF NAMES TABLE ----------
st.markdown("---")
st.markdown("### 📅 College Opening Timings")
st.table([
    {"Day / Place": "College Opening", "Time": "9:00 AM - 4:00 PM"},
    {"Day / Place": "Lunch Break", "Time": "1:00 PM - 2:00 PM"},
    {"Day / Place": "Office", "Time": "9:00 AM - 5:00 PM"},
    {"Day / Place": "Library", "Time": "9:00 AM - 8:00 PM"},
    {"Day / Place": "Canteen", "Time": "8:00 AM - 6:00 PM"},
])

st.markdown("### 👩‍🏫 Our Staff Members")
st.table([
    {"Name": "Dr. Ramesh Sir", "Subject": "Maths", "Room": "Room 201"},
    {"Name": "Dr. Suresh Sir", "Subject": "Physics", "Room": "Room 202"},
    {"Name": "Dr. Priya Madam", "Subject": "Computer Science", "Room": "Room 203"},
    {"Name": "Dr. Anitha Madam", "Subject": "English", "Room": "Room 204"},
    {"Name": "Mr. Kumar Sir", "Subject": "Hostel Warden", "Room": "Hostel Office"},
])

st.markdown("---")
st.markdown("### 📋 What can you ask?")
st.markdown("- What is hostel fee? | 2 sharing fee? | 3 sharing fee?\n- What is food menu? | Sunday special?\n- What is canteen price? | Library timings?")
