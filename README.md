# AskMyVideo 

**Turn your meetings into searchable knowledge.**

AI Meeting Assistant converts meeting recordings and YouTube videos into structured, searchable information. It transcribes conversations, generates summaries, extracts important details, and lets you ask questions about the meeting using AI-powered Retrieval-Augmented Generation (RAG).

##  Features

- **YouTube Support:** Process audio from YouTube videos using a URL.
- **File Upload:** Upload local audio and video recordings.
- **Audio Processing:** Convert audio formats and split long recordings into manageable chunks using FFmpeg and Pydub.
- **Speech-to-Text:** Generate English transcripts using locally running OpenAI Whisper.
- **Multilingual Transcription:** Support Hinglish transcription using Sarvam AI, with English translation.
- **AI-Powered Summarization:** Generate concise and structured meeting summaries.
- **Automatic Title Generation:** Generate meaningful titles based on meeting content.
- **Action Item Extraction:** Identify tasks and follow-up activities discussed during meetings.
- **Key Decision Extraction:** Highlight important decisions made during discussions.
- **Open Question Detection:** Identify unresolved questions and discussion points.
- **AI Meeting Chat:** Ask questions about the meeting and receive context-aware answers using RAG.
- **Vector Search:** Retrieve relevant transcript sections using semantic similarity.

##  Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Flask | Web application framework and user interface |
| yt-dlp | YouTube audio downloading |
| FFmpeg | Audio conversion and processing |
| Pydub | Audio manipulation and chunking |
| OpenAI Whisper | Local speech-to-text transcription |
| Sarvam AI | Hinglish transcription and English translation |
| OpenAI API | Meeting summaries, title generation, information extraction and AI responses |
| LangChain | LLM orchestration and RAG pipeline |
| Sentence Transformers | Text embedding generation |
| all-MiniLM-L6-v2 | Embedding model |
| ChromaDB | Vector storage and similarity search |
| LangChain Chroma | ChromaDB integration |
| FPDF2 | PDF report generation |

##  How It Works

1. **Input:** Provide a YouTube URL or upload an audio/video recording.
2. **Audio Extraction:** Extract and convert the audio into WAV format.
3. **Audio Chunking:** Split longer recordings into smaller audio segments.
4. **Transcription:** Generate the transcript using Whisper or Sarvam AI, depending on the selected language.
5. **Information Extraction:** Use OpenAI to generate a meeting title, summary, action items, key decisions and open questions.
6. **Text Embeddings:** Convert transcript chunks into vector embeddings using Sentence Transformers.
7. **Vector Storage:** Store embeddings in ChromaDB.
8. **AI Chat:** Retrieve relevant transcript chunks and use OpenAI to generate answers based on the meeting context.
9. **Export:** Generate downloadable meeting reports in supported formats.

##  RAG Architecture

The application uses Retrieval-Augmented Generation (RAG) to answer questions based on meeting transcripts.

- Transcript is divided into smaller text chunks.
- Each chunk is converted into an embedding using `all-MiniLM-L6-v2`.
- Embeddings are stored in ChromaDB.
- When a user asks a question, relevant chunks are retrieved through similarity search.
- Retrieved context is passed to the OpenAI API along with the question.
- The model generates a context-aware response based on the retrieved meeting content.

## 📂 Project Structure

```text
AI-Meeting-Assistant/
│
├── core/
│   ├── transcriber.py
│   ├── summarizer.py
│   ├── extractor.py
│   ├── rag_engine.py
│   └── vector_store.py
│
├── utils/
│   └── audio_processor.py
│
├── downloads/
├── vector_db/
│
├── app.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

*Note: Update the structure above to match your actual project folders and filenames.*

##  Installation and Setup

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd AI-Meeting-Assistant
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Install FFmpeg

FFmpeg is required for audio extraction and conversion.

Download it from:

https://ffmpeg.org/download.html

Add FFmpeg to your system PATH and verify the installation:

```bash
ffmpeg -version
```

### 5. Configure Environment Variables

Create a `.env` file in the project root directory:

```env
OPENAI_API_KEY=your_openai_api_key
SARVAM_API_KEY=your_sarvam_api_key

WHISPER_MODEL=small
SARVAM_STT_MODEL=saaras:v2.5
```

Replace the placeholder values with your actual API keys.

**Important:** Never commit your `.env` file or expose your API keys publicly.

### 6. Run the Application

```bash
python app.py
```

The application will start locally. Open the URL displayed in your terminal (usually `http://127.0.0.1:5000`) in your browser.

The application will open in your browser.

##  Requirements

- Python 3.10 or above
- FFmpeg installed and configured in PATH
- OpenAI API key
- Sarvam AI API key (for Hinglish transcription)
- Internet connection for API calls and YouTube downloads

**Note:** Whisper and the embedding model run locally, so sufficient RAM and processing resources are recommended.

##  Future Improvements

- Speaker identification and diarization.
- Real-time meeting transcription.
- Support for additional regional languages.
- Meeting history and searchable archives.
- Improved processing speed and caching.
- More export formats and detailed meeting reports.

##  Author

**Prithesh R Shetty**

GitHub: [PritheshShetty11](https://github.com/PritheshShetty11)
