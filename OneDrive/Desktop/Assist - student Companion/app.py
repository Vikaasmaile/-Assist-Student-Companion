import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import google.generativeai as genai

st.set_page_config(page_title="Assist - Student Companion | College Assistant", page_icon="🎓", layout="wide")

import os
API_KEY = os.getenv("GCP_API_KEY")
GEMINI_API_KEY = API_KEY
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-1.5-flash")

st.markdown("""
<style>
    .main-header {
        background: linear-gradient(90deg, #1e3a8a, #3b82f6);
        padding: 20px;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin-bottom: 20px;
    }
    .chat-box {
        background: #f8fafc;
        padding: 15px;
        border-radius: 10px;
        border-left: 4px solid #3b82f6;
        margin: 10px 0px;
    }
    .source-box { font-size: 12px; color: #64748b; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="main-header">
    <h1>🎓 Assist - Student Companion</h1>
    <p>Your AI-Powered College Knowledge Assistant | RAG + LLM (Gemini)</p>
</div>
""", unsafe_allow_html=True)

with st.sidebar:
    st.title("About Assist - Student Companion")
    st.write("Ask anything about JNTUH, hostel, placement, library, exams, bus and scholarship.")
    st.markdown("---")
    st.markdown("**Technology Stack**")
    st.markdown("- Python\n- Streamlit\n- RAG Architecture\n- TF-IDF + Cosine Similarity\n- LLM: Google Gemini")
    st.markdown("---")
    st.success("LLM: Gemini 1.5 Flash Active")
    st.info("Data Source: college_data.txt")

@st.cache_resource
def load_data():
    with open("college_data.txt", "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip()]
    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform(lines)
    return lines, vectorizer, vectors

lines, vectorizer, vectors = load_data()

if "messages" not in st.session_state:
    st.session_state.messages = []

st.subheader("Quick Questions")
col1, col2, col3, col4 = st.columns(4)
if col1.button("🏠 Hostel Fees?"):
    st.session_state.question = "What is hostel fees?"
if col2.button("💼 Placement?"):
    st.session_state.question = "What is placement package?"
if col3.button("📚 Library Timings?"):
    st.session_state.question = "What are library timings?"
if col4.button("🚌 Bus Facility?"):
    st.session_state.question = "Bus facility available?"

question = st.text_input("Ask your question here:", value=st.session_state.get("question", ""), placeholder="e.g. What is the hostel fees?")

if st.button("Ask Assist", type="primary") and question:
    q_vec = vectorizer.transform([question])
    scores = cosine_similarity(q_vec, vectors)[0]
    best_idx = scores.argmax()
    confidence = scores[best_idx]
    top_idx = scores.argsort()[-3:][::-1]
    retrieved_context = " ".join([lines[i] for i in top_idx])

    prompt = f"""
    You are Assist - Student Companion, a helpful college assistant.
    Use ONLY the context below to answer. Do not hallucinate.
    Context: {retrieved_context}
    Question: {question}
    Answer in simple, friendly English in 2-3 lines.
    """
    try:
        response = model.generate_content(prompt)
        final_answer = response.text
    except Exception as e:
        final_answer = retrieved_context

    st.session_state.messages.append((question, final_answer, confidence))

for q, ans, conf in reversed(st.session_state.messages):
    st.markdown(f"**You:** {q}")
    st.markdown(f"""
    <div class="chat-box">
        <b>🤖 Assist:</b> {ans}<br>
        <span class="source-box">Confidence: {conf:.2f} | Source: college_data.txt | RAG + LLM (Gemini)</span>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")
st.subheader("💬 Didn't Get Answer? Ask Here")
st.write("Did not get the answer? Type your question here, I will add it later.")
new_q_only = st.text_input("Your Question:", placeholder="e.g. What is JNTU exam date?")
if st.button("Submit Question"):
    if new_q_only:
        with open("pending_queries.txt", "a", encoding="utf-8") as f:
            f.write(f"\nQuestion: {new_q_only}\n")
        st.success("✅ Question Saved! I will check the answer and add it.")
    else:
        st.warning("Please type your question!")

st.subheader("⭐ Feedback")
feedback = st.radio("How is Assist?", ["Excellent", "Good", "Need Improvement"])
feedback_text = st.text_area("Your Feedback:")
if st.button("Submit Feedback"):
    if feedback_text:
        with open("feedback.txt", "a", encoding="utf-8") as f:
            f.write(f"\nFeedback: {feedback} - {feedback_text}\n")
        st.success("Thank you! Feedback saved.")
    else:
        st.warning("Please write some feedback!")

st.markdown("---")
st.header("🎓 Student Info - Starting to Ending")
choice = st.selectbox("Select Your Stage:", ["Admission", "ID Card", "Hall Ticket", "Marks Memos", "Fees & Attendance", "TC", "Migration Certificate", "Provisional Certificate", "Degree Certificate (OD)", "Bonafide / Study / Conduct"])
data = {
"Admission": "Required Documents: 10th Memo, Inter Memo, Caste Certificate, Income Certificate, Aadhar Card and Inter TC.",
"ID Card": "Required: Admission Number, Photo, Branch and Year. The same ID Card is used for Library.",
"Hall Ticket": "Download from JNTU website. Hall Ticket and ID Card are compulsory for exams.",
"Marks Memos": "Semester wise memos are issued by the college. If you have a backlog, you must write the Supply exam.",
"Fees & Attendance": "75% Attendance is compulsory. Keep all Fee Receipts safely.",
"TC": "Transfer Certificate is issued after course completion. No Dues Certificate is required from Library, Lab and Hostel.",
"Migration Certificate": "Issued by JNTU. It is required for Higher Studies.",
"Provisional Certificate": "Provisional Certificate is issued after Final Semester. It is useful for Jobs.",
"Degree Certificate (OD)": "Original Degree is issued in Convocation. You must apply for JNTU Convocation.",
"Bonafide / Study / Conduct": "Apply in the college office. It will be issued within 2-3 days."
}
st.info(data[choice])

st.markdown("---")
st.caption("Developed by Vikaas | Assist - Student Companion - RAG + LLM Based College Assistant | 2026")