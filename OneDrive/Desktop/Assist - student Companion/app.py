import streamlit as st
import re

st.set_page_config(page_title="Student Companion", page_icon="🎓")
st.title("🎓 Student Companion")
st.write("JNTUH gurinchi emaina adugu!")

# data chaduvuthundi
try:
    with open("college_data.txt", "r", encoding="utf-8") as f:
        lines = [l.strip() for l in f if l.strip()]
except:
    lines = []

stop = {"is","the","a","an","in","on","at","to","for","of","and","what","how","much","tell","me","about","entha","emi","ela","gurinchi","ekkada","evaru","when","where","who","fee","fees"}

def words(s):
    return set(re.findall(r"[a-z0-9]+", s.lower()))

q = st.text_input("Nee question ikkada type cheyyi:")

if st.button("Ask") and q:
    qw = words(q) - stop
    # hostel fee lanti daniki fee ni malli kaluputham
    if "hostel" in q.lower() or "fee" in q.lower():
        qw = words(q)
    
    best = None
    best_score = 0
    for line in lines:
        lw = words(line)
        score = len(qw & lw)
        # hostel fee ki rendu words unte ekkuva score
        if score > best_score:
            best_score = score
            best = line
    
    if best and best_score > 0:
        st.success(best)
    else:
        st.warning("Sorry, dani gurinchi na daggara info ledu. Inko la adugu.")
