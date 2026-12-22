# AI Meeting Assistant 🎙️

An AI-powered meeting assistant that converts YouTube videos and local audio/video files into transcripts, generates meeting summaries, extracts action items and key decisions, and allows users to interact with meeting content through a Retrieval-Augmented Generation (RAG) system.

The project combines speech-to-text models, Large Language Models (LLMs), vector databases, and semantic search to make meeting information easier to understand and access.

## ✨ Features

- **Audio and Video Input:** Accepts YouTube URLs and local audio/video files.
- **Audio Processing:** Converts audio into WAV format and splits long recordings into smaller chunks.
- **Multilingual Transcription:** Uses OpenAI Whisper for transcription and Sarvam AI for Hinglish audio transcription with English translation.
- **AI Meeting Summary:** Generates concise and structured meeting summaries using Mistral AI.
- **Automatic Title Generation:** Generates professional meeting titles based on the transcript.
- **Action Item Extraction:** Identifies tasks, responsible persons, and deadlines.
- **Key Decision Extraction:** Extracts important decisions made during meetings.
- **Open Question Detection:** Identifies unresolved questions and topics requiring follow-up.
- **Chat with Meetings (RAG):** Allows users to ask questions about meeting content and receive context-based answers.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| yt-dlp | YouTube audio downloading |
| FFmpeg | Audio processing and conversion |
| Pydub | Audio manipulation and chunking |
| OpenAI Whisper | Speech-to-text transcription |
| Sarvam AI | Hinglish speech-to-text translation |
| Mistral AI | Summarization, title generation and information extraction |
| LangChain | LLM orchestration and RAG pipelines |
| Hugging Face | Text embedding generation |
| ChromaDB | Vector storage and similarity search |
| Sentence Transformers | Text embeddings using all-MiniLM-L6-v2 |

## 📂 Project Structure

```text
AI-Meeting-Assistant/
│
├── core/
│   ├── transcriber.py       # Audio transcription using Whisper and Sarvam
│   ├── sammarize.py         # Meeting summary and title generation
│   ├── exactor.py           # Action items, decisions and questions
│   ├── rag_engine.py        # RAG pipeline and meeting Q&A
│   └── vector_store.py      # Embeddings and ChromaDB operations
│
├── utils/
│   └── audio_processor.py   # Audio downloading, conversion and chunking
│
├── downloads/               # Downloaded and processed audio files
├── vector_db/               # Persistent ChromaDB storage
│
├── main.py                  # Main application entry point
├── requirements.txt         # Python dependencies
├── .env                     # API keys and environment variables
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd AI-Meeting-Assistant
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows (PowerShell):**

```powershell
.\venv\Scripts\Activate.ps1
```

**Windows (Git Bash):**

```bash
source venv/Scripts/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Install FFmpeg

FFmpeg is required for audio conversion and processing.

Download it from:

https://ffmpeg.org/download.html

Make sure FFmpeg is added to your system PATH.

### 5. Configure Environment Variables

Create a `.env` file in the root directory:

```env
MISTRAL_API_KEY=your_mistral_api_key
SARVAM_API_KEY=your_sarvam_api_key

WHISPER_MODEL=small
SARVAM_STT_MODEL=saaras:v2.5
```

Replace the placeholder values with your actual API keys.

**Note:** Never upload your `.env` file or expose your API keys publicly.

## 🚀 Running the Project

Run the main Python file:

```bash
python main.py
```

Enter a YouTube URL or the path to a local audio/video file when prompted.

Select the transcription language:

- `english` – Uses OpenAI Whisper for transcription.
- `hinglish` – Uses Sarvam AI for transcription and English translation.

## 🔄 Application Workflow

```text
       YouTube URL / Local Audio or Video
                     |
                     v
              Audio Processing
                     |
          Download / Convert to WAV
                     |
                     v
                Audio Chunking
                     |
                     v
              Speech Transcription
               /             \
          Whisper           Sarvam AI
               \             /
                     |
                     v
                Full Transcript
                     |
          +----------+-----------+
          |          |           |
          v          v           v
       Generate   Generate    Extract Action
        Title      Summary       Items
          |          |           |
          +----------+-----------+
                     |
              Extract Decisions
                     |
              Extract Questions
                     |
                     v
              Build Vector Store
                     |
                     v
                RAG Pipeline
                     |
                     v
             Chat with Meeting
```

## 💬 Chat with Your Meeting

The project uses Retrieval-Augmented Generation (RAG) to answer questions based on the meeting transcript.

The transcript is split into smaller chunks, converted into vector embeddings using `all-MiniLM-L6-v2`, and stored in ChromaDB.

When a user asks a question:

1. The question is used to retrieve the most relevant transcript chunks.
2. The retrieved context is passed to the Mistral AI model.
3. The model generates an answer based on the meeting transcript.

Example questions:

- What were the main topics discussed?
- Who is responsible for the assigned tasks?
- What decisions were made during the meeting?
- What questions are still unresolved?

The RAG prompt instructs the model to respond when information is unavailable in the transcript rather than inventing an answer.

## 📌 Future Scope

- Develop an interactive web interface using Streamlit.
- Support real-time meeting transcription.
- Add speaker identification and diarization.
- Export meeting summaries and action items as PDF documents.
- Improve meeting search and conversation history management.

## 👨‍💻 Author

**Prithesh R Shetty**

[GitHub](https://github.com/PritheshShetty11)

