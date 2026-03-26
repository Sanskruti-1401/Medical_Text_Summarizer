from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import shutil
import os

from model import summarize_medical_paper, extract_pdf_text

app = FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class TextRequest(BaseModel):
    text: str

@app.get("/")
def home():
    return {"message": "Medical Summarizer Running 🚀"}

@app.post("/summarize")
async def summarize_text(request: TextRequest):

    extractive, abstractive = summarize_medical_paper(request.text)

    return {
        "extractive_summary": extractive,
        "abstractive_summary": abstractive
    }

@app.post("/upload_pdf")
async def upload_pdf(file: UploadFile = File(...)):

    file_path = f"temp_{file.filename}"

    try:
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        extracted_text = extract_pdf_text(file_path)

        extractive, abstractive = summarize_medical_paper(extracted_text)

        return {
            "extracted_text": extracted_text[:2000],
            "extractive_summary": extractive,
            "abstractive_summary": abstractive
        }

    finally:
        if os.path.exists(file_path):
            os.remove(file_path)