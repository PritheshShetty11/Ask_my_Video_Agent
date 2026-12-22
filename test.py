from dotenv import load_dotenv
load_dotenv() #must before any core imports

from core.transcriber import transcribe_all
from utils.audio_processor import process_input
from core.sammarize import generate_title,summarize
from core.exactor import extract_action_items,extract_key_decisions,extract_questions


source="https://youtu.be/QEoyhJNlSnU?si=AY_wZVl9yi6JzLPJ"
language="english" #for "Hinglish" sarvam

chunks=process_input(source)
transcript=transcribe_all(chunks,language=language)

print("Transcript")
print(transcript[:300]+"...." if len(transcript)>300 else transcript)

title=generate_title(transcript)
summary=summarize(transcript)

print("\n"+"-"*30)
print(title)

print("\n"+"-"*30)
print(summary)

action_items=extract_action_items(transcript)
key_decisions=extract_key_decisions(transcript)
questions=extract_questions(transcript)


print("\n"+"-"*30)
print(action_items)

print("\n"+"-"*30)
print(key_decisions)

print("\n"+"-"*30)
print(questions)
