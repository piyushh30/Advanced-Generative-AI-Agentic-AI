"""Minimal Streamlit shell for the integrated placement-preparation project.

Run with: streamlit run app.py
Extend the TODO functions with the RAG and agent modules from earlier sessions.
"""
import streamlit as st

st.set_page_config(page_title="Placement Preparation Assistant", page_icon="🎓")
st.title("Placement Preparation Assistant")
st.caption("Learning support demo — verify all generated guidance.")

question = st.text_area("Ask a placement-preparation question")
if st.button("Submit", type="primary"):
    if not question.strip():
        st.warning("Enter a question first.")
    else:
        st.info(
            "Starter UI only. Connect the RAG retrieval function and agent "
            "workflow here, then display retrieved source references."
        )
        st.write("Your question:", question)

st.divider()
st.subheader("Safety")
st.write(
    "Do not upload confidential resumes or personal data without consent. "
    "This tool is for preparation support, not hiring or eligibility decisions."
)
