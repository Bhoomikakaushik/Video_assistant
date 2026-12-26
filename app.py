
import os
import tempfile
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv

load_dotenv()

# Load API keys from Streamlit Cloud secrets if deployed
try:
    for key in ["GROQ_API_KEY", "SARVAM_API_KEY"]:
        if key in st.secrets:
            os.environ[key] = st.secrets[key]
except Exception:
    pass

from main import run_pipeline
from core.rag_engine import ask_question


# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="AI Video Assistant",
    page_icon="🎥",
    layout="wide"
)


# ---------------- SESSION STATE ----------------

if "meeting_result" not in st.session_state:
    st.session_state.meeting_result = None

if "rag_chain" not in st.session_state:
    st.session_state.rag_chain = None

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>
    .block-container {
        padding-top: 2rem;
        max-width: 1150px;
    }

    .hero {
        padding: 30px;
        border-radius: 15px;
        background: linear-gradient(120deg, #182848, #304878);
        margin-bottom: 25px;
    }

    .hero h1 {
        color: white;
    }

    .hero p {
        color: #d8e4ff;
    }
</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------

st.markdown("""
<div class="hero">
    <h1>🎥 AI Video & Meeting Assistant</h1>
    <p>Summarize videos, extract meeting insights and chat with your recordings.</p>
</div>
""", unsafe_allow_html=True)


# ---------------- INPUT SECTION ----------------

st.header("Process a new recording")

input_type = st.radio(
    "Choose input type",
    ["YouTube URL", "Upload Audio / Video"],
    horizontal=True
)

source = None
uploaded_file = None

if input_type == "YouTube URL":

    source = st.text_input(
        "YouTube URL",
        placeholder="https://www.youtube.com/watch?v=..."
    )

else:

    uploaded_file = st.file_uploader(
        "Upload your recording",
        type=["mp3", "wav", "m4a", "mp4", "mov", "mpeg"]
    )


language = st.selectbox(
    "Transcription language",
    ["english", "hinglish"]
)


# ---------------- PROCESS RECORDING ----------------

if st.button("🚀 Generate Meeting Insights", type="primary"):

    if input_type == "YouTube URL" and not source:
        st.warning("Please enter a YouTube URL.")

    elif input_type == "Upload Audio / Video" and uploaded_file is None:
        st.warning("Please upload a recording.")

    else:

        temp_path = None

        try:
            # Save uploaded file temporarily
            if uploaded_file is not None:

                suffix = Path(uploaded_file.name).suffix

                with tempfile.NamedTemporaryFile(
                    delete=False,
                    suffix=suffix
                ) as temp_file:

                    temp_file.write(uploaded_file.getbuffer())
                    temp_path = temp_file.name

                source = temp_path

            # Clear previous meeting only when starting a new one
            st.session_state.meeting_result = None
            st.session_state.rag_chain = None
            st.session_state.chat_history = []

            with st.spinner(
                "Processing recording... Please wait."
            ):

                result = run_pipeline(
                    source,
                    language=language
                )

                # Store the complete result and RAG chain
                st.session_state.meeting_result = result
                st.session_state.rag_chain = result["rag_chain"]

            st.success("Meeting processed successfully!")

        except Exception as e:
            st.error(f"Processing failed: {str(e)}")

        finally:
            if temp_path and os.path.exists(temp_path):
                os.remove(temp_path)


# ---------------- DISPLAY RESULTS ----------------

result = st.session_state.meeting_result

if result:

    st.divider()

    st.title(f"📌 {result['title']}")

    # Summary
    st.subheader("📝 Meeting Summary")
    st.write(result["summary"])

    # Insights
    tab1, tab2, tab3, tab4 = st.tabs([
        "📋 Action Items",
        "🔑 Key Decisions",
        "❓ Open Questions",
        "📄 Transcript"
    ])

    with tab1:
        st.write(result["action_items"])

    with tab2:
        st.write(result["key_decisions"])

    with tab3:
        st.write(result["questions"])

    with tab4:

        transcript = result["transcript"]

        st.text_area(
            "Full Transcript",
            transcript,
            height=350
        )

        st.download_button(
            "⬇️ Download Transcript",
            transcript,
            file_name="transcript.txt",
            mime="text/plain"
        )

    # ---------------- CHAT WITH MEETING ----------------

    st.divider()
    st.header("💬 Chat with Your Meeting")

    st.caption(
        "Ask questions about the recording. "
        "The existing RAG chain will be reused."
    )

    # Display previous messages
    for message in st.session_state.chat_history:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Ask a new question
    question = st.chat_input(
        "Ask something about your meeting..."
    )

    if question:

        st.session_state.chat_history.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):

            try:
                with st.spinner("Finding an answer..."):

                    # IMPORTANT:
                    # This calls only the existing RAG chain.
                    # It does NOT call run_pipeline() or Whisper.
                    answer = ask_question(
                        st.session_state.rag_chain,
                        question
                    )

                st.markdown(answer)

                st.session_state.chat_history.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as e:
                st.error(f"Unable to answer: {str(e)}")

else:

    st.info(
        "Upload a recording or enter a YouTube URL to get started."
    )


# ---------------- FOOTER ----------------

st.divider()

st.caption(
    "Built with Python | Streamlit | Whisper | LangChain | Groq | RAG"
)
