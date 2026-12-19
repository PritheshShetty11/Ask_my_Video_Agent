from core.transcriber import transcribe_all
from utils.audio_processor import process_input
source="https://youtu.be/UAkQhCV2v_o?si=OUc1BDXmsvAVInOd"
chunks=process_input(source)
text=transcribe_all(chunks)
print(text)