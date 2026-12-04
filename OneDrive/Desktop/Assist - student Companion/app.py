import streamlit as st
import difflib

st.set_page_config(page_title="Student Companion", page_icon="🎓")
st.title("🎓 Student Companion")
st.write("College gurinchi emaina adugu!")

# college_data.txt chaduvuthundi
try:
    with open("college_data.txt", "r", encoding="utf-8") as f:
        lines = [l.strip() for l in f if l.strip()]
except:
    lines = []

# Q|A format lo untayi - Q ki A tho match chesthundi
qa = []
for i in range(0, len(lines)-1, 2):
    qa.append((lines[i], lines[i+1]))

q = st.text_input("Nee question ikkada type cheyyi:")

if st.button("Ask") and q:
    questions = [x[0] for x in qa]
    match = difflib.get_close_matches(q, questions, n=1, cutoff=0.3)
    if match:
        for que, ans in qa:
            if que == match[0]:
                st.success(ans)
                break
    else:
        st.warning("Sorry, dani gurinchi na daggara info ledu. Inko la adugu.")
