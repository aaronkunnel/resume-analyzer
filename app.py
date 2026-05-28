import streamlit as st
import os
from docx import Document
import PyPDF2

st.title("Resume Keyword Analyzer")

uploaded_files = st.file_uploader(
    "Upload Resume Files",
    type=["pdf","docx","txt"],
    accept_multiple_files=True
)

keywords = st.text_input(
    "Enter keywords (comma separated)"
)

def extract_text(file):

    text = ""
    extension = os.path.splitext(file.name)[1].lower()

    try:
        if extension == ".pdf":
            reader = PyPDF2.PdfReader(file)
            for page in reader.pages:
                text += page.extract_text() or ""

        elif extension == ".docx":
            document = Document(file)
            for para in document.paragraphs:
                text += para.text + "\n"

        elif extension == ".txt":
            text = file.read().decode("utf-8")

    except Exception as e:
        st.error(f"Error: {e}")

    return text.lower()

if st.button("Analyze"):

    if uploaded_files and keywords:

        keyword_list = [
            k.strip().lower()
            for k in keywords.split(",")
        ]

        st.subheader("Results")

        for file in uploaded_files:

            content = extract_text(file)

            matched = [
                k for k in keyword_list
                if k in content
            ]

            if matched:
                st.success(
                    f"{file.name} → Match Found: {', '.join(matched)}"
                )
            else:
                st.warning(
                    f"{file.name} → No Match"
                )