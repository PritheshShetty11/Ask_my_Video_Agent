"""Flask UI for AskMyVideo. The AI pipeline in main.py is used unchanged."""
import threading
import uuid
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from flask import Flask, jsonify, render_template, request

from main import run_pipeline          # main.py's CLI is behind __main__, so importing is safe
from core.rag_engine import ask_question

BASE = Path(__file__).parent
UPLOADS = BASE / "uploads"
UPLOADS.mkdir(exist_ok=True)

# Uploads are converted by pydub/FFmpeg in utils/audio_processor.py.
ALLOWED = [".mp3", ".wav", ".m4a", ".mp4", ".mkv", ".mov", ".webm"]
# Add the libraries and models used inside core/ and utils/ here.
TECH = ["Python", "Flask", "yt-dlp", "pydub", "FFmpeg", "python-dotenv", "Retrieval-augmented generation (RAG)"]
YOUTUBE = {"youtube.com", "www.youtube.com", "m.youtube.com", "youtu.be"}

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 500 * 1024 * 1024
jobs = {}                              # in memory: cleared when the server restarts
pipeline_lock = threading.Lock()       # one video at a time (pipeline may share files)


def error(message, code=400):
    return jsonify(error=message), code


def work(job_id, source, language, upload):
    job = jobs[job_id]
    try:
        with pipeline_lock:
            job["status"] = "processing"
            result = run_pipeline(source, language)
        job["chain"] = result.pop("rag_chain")   # each video keeps its own chain
        job["result"] = result
        job["status"] = "done"
    except Exception as exc:
        app.logger.exception("Processing failed")
        job.update(status="error", error=f"Processing failed: {exc}"[:500])
    finally:
        if upload:
            # also removes the _converted.wav and chunk files made from this upload
            for path in UPLOADS.glob(f"{upload.stem}*"):
                path.unlink(missing_ok=True)


@app.get("/")
def index():
    return render_template("index.html", tech=TECH)


@app.get("/app")
def workspace():
    return render_template("app.html", accept=",".join(ALLOWED))


@app.post("/api/process")
def process():
    language = request.form.get("language", "")
    if language not in ("english", "hinglish"):
        return error("Choose English or Hinglish.")
    upload = None
    if request.form.get("mode") == "url":
        source = request.form.get("url", "").strip()
        parsed = urlparse(source)
        if parsed.scheme not in ("http", "https") or parsed.hostname not in YOUTUBE:
            return error("Paste a full YouTube link, starting with https://")
        # Keep only the single video, so a playlist link does not download every entry.
        video = parse_qs(parsed.query).get("v")
        if video:
            source = f"https://www.youtube.com/watch?v={video[0]}"
        elif parsed.path.rstrip("/") in ("", "/playlist"):
            return error("Paste a link to one video, not a playlist or channel page.")
        else:
            source = f"https://{parsed.hostname}{parsed.path}"
    else:
        file = request.files.get("file")
        if not file or not file.filename:
            return error("Choose a file to upload.")
        ext = Path(file.filename).suffix.lower()
        if ext not in ALLOWED:
            return error("Unsupported file type. Use " + ", ".join(ALLOWED))
        upload = UPLOADS / f"{uuid.uuid4().hex}{ext}"
        file.save(upload)
        source = str(upload)
    job_id = uuid.uuid4().hex
    jobs[job_id] = {"status": "queued"}
    threading.Thread(target=work, args=(job_id, source, language, upload), daemon=True).start()
    return jsonify(job_id=job_id), 202


@app.get("/api/jobs/<job_id>")
def status(job_id):
    job = jobs.get(job_id)
    if not job:
        return error("Session not found. Process the video again.", 404)
    return jsonify({k: v for k, v in job.items() if k != "chain"})


@app.post("/api/chat")
def chat():
    data = request.get_json(silent=True) or {}
    job = jobs.get(data.get("job_id"))
    question = str(data.get("question", "")).strip()
    if not job or "chain" not in job:
        return error("Session not found. Process the video again.", 404)
    if not question:
        return error("Type a question first.")
    try:
        return jsonify(answer=str(ask_question(job["chain"], question)))
    except Exception as exc:
        app.logger.exception("Chat failed")
        return error(f"Could not answer: {exc}"[:500], 500)


@app.errorhandler(413)
def too_large(_):
    return error("That file is larger than 500 MB.", 413)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, threaded=True)
