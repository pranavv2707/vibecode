import fitz

def extract_text(pdf_path):
    doc = fitz.open(pdf_path)
    return " ".join([page.get_text() for page in doc])

text = extract_text("pdf1.pdf")
#print(text[:500])  # just print first 500 chars to check

import requests

def ask_ollama(prompt):
    res = requests.post("http://localhost:11434/api/generate", json={
        "model": "llama3.2:1b",
        "prompt": prompt,
        "stream": False
    })
    return res.json()["response"]

# Test summary
summary = ask_ollama(f"Summarize this in exactly 5 bullet points:\n\n{text[:2000]}")
print(summary)

# Flashcards
flashcards = ask_ollama(f"Generate exactly 5 flashcards as Q&A pairs from this text:\n\n{text[:2000]}")
print("\n--- FLASHCARDS ---")
print(flashcards)

# Practice questions
questions = ask_ollama(f"Write exactly 3 short answer practice questions from this text:\n\n{text[:2000]}")
print("\n--- PRACTICE QUESTIONS ---")
print(questions)
