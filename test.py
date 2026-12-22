
from dotenv import load_dotenv
load_dotenv()

from utils.audio_processor import process_input
import os

from core.transcriber import transcribe_all
from core.summarizer import summarize, generate_title

from core.extractor import (
    extract_action_items,
    extract_key_decisions,
    extract_questions
)

source = "https://www.youtube.com/watch?v=_Q-e_nczWqM&t=223s"

print("Starting audio processing...")

chunks = process_input(source)

print("\nDownload and chunking successful!")
print("Number of chunks:", len(chunks))

for chunk in chunks:
    print(chunk, os.path.exists(chunk))




transcript = transcribe_all(chunks, language="english")

print("\nTRANSCRIPT:")
print(transcript[:1000])



title = generate_title(transcript)
summary = summarize(transcript)

print("TITLE:", title)
print("SUMMARY:", summary)




action_items = extract_action_items(transcript)
decisions = extract_key_decisions(transcript)
questions = extract_questions(transcript)

print("ACTION ITEMS:", action_items)
print("KEY DECISIONS:", decisions)
print("OPEN QUESTIONS:", questions)