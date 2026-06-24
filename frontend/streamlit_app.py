import streamlit as st
import requests

st.set_page_config(
    page_title="Healthcare PDF Chatbot",
    layout="wide"
)

st.markdown("""
<style>

.stApp {
    background-color: #0E1117;
    color: white;
}

.chat-box {
    padding: 20px;
    border-radius: 10px;
    background-color: #1E1E1E;
}

</style>
""", unsafe_allow_html=True)

st.title("🩺 Healthcare PDF Intelligence Chatbot")

with st.sidebar:

    st.header("Upload PDF")

    uploaded_file = st.file_uploader(
        "Choose PDF",
        type=["pdf"]
    )

    if uploaded_file:

        files = {
            "file": uploaded_file
        }

        with st.spinner("Uploading PDF..."):

            response = requests.post(
                "http://127.0.0.1:8000/upload",
                files=files
            )

        st.success(
            "PDF uploaded successfully!"
        )

st.subheader("Ask Questions")

question = st.text_input(
    "Ask anything from PDF"
)

if st.button("Ask"):

    response = requests.post(
        "http://127.0.0.1:8000/chat",
        json={
            "question": question
        }
    )

    data = response.json()

    st.markdown("## Answer")

    st.markdown(
        f"""
        <div class='chat-box'>
        {data['answer']}
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("## Citations")

    for c in data["citations"]:

        st.write(
            f"📄 Page {c['page']} - {c['source']}"
        )