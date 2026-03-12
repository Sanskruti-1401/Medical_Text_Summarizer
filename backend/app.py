from fastapi import FastAPI
from pydantic import BaseModel
from model import summarize_medical_paper
from fastapi.middleware.cors import CORSMiddleware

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