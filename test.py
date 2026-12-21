from core.transcriber import transcribe_all
from utils.audio_processor import process_input
source="https://youtu.be/uMzUB89uSxU?si=wviVp-Dpr_xC13ye"
chunks=process_input(source)
text=transcribe_all(chunks)
print(text)