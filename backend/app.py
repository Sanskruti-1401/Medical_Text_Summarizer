from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from pdfminer.high_level import extract_text
import tempfile

from model import summarize_medical_paper

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class TextInput(BaseModel):
    text: str


@app.post("/summarize")
def summarize(data: TextInput):

    ext, abs_sum = summarize_medical_paper(data.text)

    return {
        "extractive_summary": ext,
        "abstractive_summary": abs_sum
    }


@app.post("/upload_pdf")
async def upload_pdf(file: UploadFile = File(...)):

    # Save uploaded PDF temporarily
    with tempfile.NamedTemporaryFile(delete=False) as temp:
        content = await file.read()
        temp.write(content)
        temp_path = temp.name

    # Extract text from PDF
    text = extract_text(temp_path)

    # Generate summaries
    ext, abs_sum = summarize_medical_paper(text)

    return {
        "extracted_text": text,
        "extractive_summary": ext,
        "abstractive_summary": abs_sum
    }