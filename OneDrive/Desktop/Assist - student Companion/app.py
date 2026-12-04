import streamlit as st
import re
import os
import glob

st.set_page_config(page_title="Student Companion", page_icon="🎓")
st.title("🎓 Student Companion")
st.write("Ask anything about JNTUH!")

lines = []
found_path = ""
for path in ["college_data.txt", "./college_data.txt", "../college_data.txt"]:
    if os.path.exists(path):
        found_path = path
        break
if not found_path:
    all_files = glob.glob("**/college_data.txt", recursive=True)
    if all_files:
        found_path = all_files[0]

if found_path:
    with open(found_path, "r", encoding="utf-8") as f:
        lines = [l.strip() for l in f if l.strip()]

def words(s):
    return set(re.findall(r"[a-z0-9]+", s.lower()))

q = st.text_input("Type your question here:")

if st.button("Ask") and q:
    qw = words(q)
    best = None
    best_score = 0
    for line in lines:
        score = len(qw & words(line))
        if score > best_score:
            best_score = score
            best = line
    if best and best_score > 0:
        st.success(best)
    else:
        st.warning("Sorry, I don't have information about that. Please try asking in a different way.")
