import whisper
import os

WHISPER_MODEL=os.getenv("WHISPER_MODEL","small")
_model=None

def load_model():
    global _model
    if _model is None:
        print("Loading model.......")
        _model=whisper.load_model(WHISPER_MODEL)
        print("Model succesfully loaded")
    return _model
# print(load_model())


def transcribe_chunk(chunk_path:str,translate:bool=False)->str:
    model=load_model()
    task="translate" if translate else "transcribe"
    result=model.transcribe(chunk_path,task=task,fp16=False)
    return result["text"]

def transcribe_all(chunks:list,translate:bool=False)->str:
    full_transcribe=""
    for i,chunk in enumerate(chunks):
        print(f"Transcribing chunk{i+1}")
        text=transcribe_chunk(chunk,translate=translate)
        full_transcribe +=text+" "
    print("Transcribing completed")
    return full_transcribe

# print(transcribe_all(["downloads\\The ENTIRE History of AI in 16 Minutes.wav_chunk_0.wav","downloads\\The ENTIRE History of AI in 16 Minutes.wav_chunk_0.wav"]))


