from dotenv import load_dotenv
load_dotenv()
from core.transcriber import transcribe_all
from utils.audio_processor import process_input
import os


print("KEY loaded :",os.getenv("SARVAM_API_KEY"))
print("CWD:",os.getcwd())
source="https://youtu.be/ZoIuFHw5JLw?si=moHkYMZRrmTBuku4"
language="hinglish"
chunks=process_input(source)
transcript=transcribe_all(chunks,language=language)
print(transcript)