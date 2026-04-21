from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import fitz
import requests
import shutil, os

app = FastAPI()

app.add_middleware(CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

def extract_text(pdf_path):
    doc = fitz.open(pdf_path)
    return " ".join([page.get_text() for page in doc])

def ask_ollama(prompt):
    res = requests.post("http://localhost:11434/api/generate", json={
        "model": "llama3.2:1b",
        "prompt": prompt,
        "stream": False
    })
    return res.json()["response"]

@app.post("/upload")
async def upload(file: UploadFile = File(...)):
    with open("temp.pdf", "wb") as f:
        shutil.copyfileobj(file.file, f)
    text = extract_text("temp.pdf")
    return {"text": text[:3000]}

@app.post("/generate")
async def generate(data: dict):
    text = data["text"]
    mode = data["mode"]  # "summary", "flashcards", "questions"

    prompts = {
        "summary": f"Summarize this in exactly 5 bullet points:\n\n{text}",
        "flashcards": f"Generate exactly 5 flashcards as Q&A pairs from this text:\n\n{text}",
        "questions": f"Write exactly 3 short answer practice questions from this text:\n\n{text}"
    }

    result = ask_ollama(prompts[mode])
    return {"result": result}