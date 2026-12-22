# 🎥 AI Video & Meeting Assistant

An AI-powered application that converts YouTube videos and local audio/video files into structured meeting insights. It automatically transcribes conversations, generates summaries, extracts action items and key decisions, and lets users ask questions about the recorded content using Retrieval-Augmented Generation (RAG).

## ✨ Features

- **YouTube Audio Extraction:** Download audio from YouTube videos using `yt-dlp`.
- **Local File Support:** Process locally stored audio and video files.
- **Audio Preprocessing:** Convert audio into WAV format, mono channel, and 16 kHz sample rate using FFmpeg and Pydub.
- **Audio Chunking:** Split long recordings into smaller chunks for efficient transcription.
- **Multilingual Transcription:**
  - English transcription using OpenAI Whisper.
  - Hinglish transcription and translation using Sarvam AI.
- **AI-Powered Summarization:** Generate concise and professional meeting summaries using Groq.
- **Automatic Title Generation:** Generate meaningful meeting titles from transcripts.
- **Action Item Extraction:** Identify tasks, responsible owners, and deadlines.
- **Key Decision Extraction:** Extract important decisions made during meetings.
- **Open Question Detection:** Identify unresolved questions and follow-up topics.
- **Chat with Your Meeting (RAG):** Ask questions about the transcript and receive context-based answers.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Streamlit | User interface (if using the Streamlit frontend) |
| yt-dlp | YouTube audio downloading |
| FFmpeg | Audio processing and conversion |
| Pydub | Audio manipulation and chunking |
| OpenAI Whisper | English speech transcription |
| Sarvam AI | Hinglish speech translation and transcription |
| LangChain | LLM orchestration and RAG pipeline |
| Groq API | AI-powered summarization and extraction |
| ChromaDB / Vector Store | Transcript embeddings and retrieval |
| Hugging Face | Text embeddings |
| dotenv | Environment variable management |

## 📂 Project Structure

```text
AI_Video_Assistant/
│
├── core/
│   ├── extractor.py          # Action items, decisions and questions
│   ├── rag_engine.py         # RAG pipeline and question answering
│   ├── summarizer.py         # Meeting title and summary generation
│   ├── transcriber.py        # Whisper and Sarvam transcription
│   └── vector_store.py       # Vector database operations
│
├── utils/
│   └── audio_processor.py    # Downloading, conversion and chunking
│
├── downloads/                # Downloaded and processed audio
│
├── .env                      # API keys and configuration
├── main.py                   # Main application entry point
├── test.py                   # Pipeline testing
├── packages.txt              # System dependencies, if required
├── requirements.txt          # Python dependencies
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/AI_Video_Assistant.git

cd AI_Video_Assistant
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

Install FFmpeg and make sure it is available in your system PATH.

For YouTube extraction, install Deno as the JavaScript runtime used by yt-dlp.

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
SARVAM_API_KEY=your_sarvam_api_key
```

Add any other API keys required by your embedding or vector-store configuration.

**Never commit your `.env` file or expose your API keys publicly.**

### 5. Run the application

For the current command-line pipeline:

```bash
python main.py
```

Enter a YouTube URL or local file path when prompted, followed by the transcription language:

```text
Language (english/hinglish):
```

Supported language choices:

- `english`
- `hinglish`

If you are using a Streamlit frontend, launch it with:

```bash
streamlit run main.py
```

## 🔄 Application Workflow

```text
       YouTube URL / Local Audio or Video
                      |
                      v
              Audio Extraction
                      |
                      v
             Audio Preprocessing
              (WAV, Mono, 16 kHz)
                      |
                      v
                Audio Chunking
                      |
                      v
                Transcription
               /             \
          English           Hinglish
          Whisper           Sarvam AI
               \             /
                      |
                      v
                 Transcript
                      |
          +-----------+-----------+
          |           |           |
          v           v           v
       Summary     Extraction   Title
                   /    |    \
                  /     |     \
          Action Items Decisions Questions
                      |
                      v
                Vector Store
                      |
                      v
                 RAG Pipeline
                      |
                      v
              Ask Questions About
                 Your Meeting
```

## 💬 Chat with Your Meeting

The application uses Retrieval-Augmented Generation (RAG) to answer questions based on the meeting transcript.

Example questions:

- What were the main topics discussed?
- What tasks were assigned to each person?
- What deadlines were mentioned?
- What decisions were made?
- Which questions are still unresolved?

The RAG pipeline retrieves relevant transcript context and passes it to the Groq-powered language model to generate an answer.

If the information is not available in the transcript, the assistant is instructed to say so rather than invent an answer.

## 🔐 API Configuration

This project uses external APIs for AI processing.

| Service | Usage |
|---|---|
| Groq | Summarization, title generation, extraction and RAG responses |
| Sarvam AI | Hinglish transcription and translation |

Whisper runs locally and does not require an API key.

API availability, usage limits, and pricing depend on the respective providers.

## 🎯 Project Goal

The goal of this project is to reduce the time spent manually reviewing long meetings, lectures, and video recordings by converting unstructured conversations into searchable, organized, and actionable information.

---

**Built with Python, LangChain, Groq, Whisper, Sarvam AI and RAG.**
