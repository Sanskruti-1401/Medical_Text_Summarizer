import re
import nltk
import torch
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
import fitz

nltk.download("punkt")
nltk.download("punkt_tab")

# -----------------------------
# DEVICE (GPU ⚡)
# -----------------------------
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
torch.set_grad_enabled(False)

# -----------------------------
# MODEL
# -----------------------------
model_name = "google/flan-t5-base"

tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSeq2SeqLM.from_pretrained(model_name).to(device)

if device.type == "cuda":
    model = model.half()

# -----------------------------
# PDF TEXT EXTRACTION
# -----------------------------
def extract_pdf_text(file_path):
    text = ""
    doc = fitz.open(file_path)

    for page in doc:
        blocks = page.get_text("blocks")
        blocks = sorted(blocks, key=lambda b: (b[1], b[0]))

        for b in blocks:
            text += b[4] + "\n"

    return text


# -----------------------------
# CLEAN TEXT (FINAL)
# -----------------------------
def clean_text(text):

    text = text.replace("\n", " ")

    # Fix broken words
    text = re.sub(r"-\s+", "", text)
    text = re.sub(r'([a-z])([A-Z])', r'\1 \2', text)

    # Fix medical terms
    text = re.sub(r"(\d{4})\s*n\s*Co\s*V", r"\1-nCoV", text)
    text = re.sub(r"SARS\s*[-]?\s*Co\s*V", "SARS-CoV", text)
    text = re.sub(r"MERS\s*[-]?\s*Co\s*V", "MERS-CoV", text)

    # Remove author / affiliations
    text = re.sub(r"Author.*?Abstract", "Abstract", text, flags=re.DOTALL)
    text = re.sub(r"\(.*?\)", " ", text)

    # Remove emails / downloads
    text = re.sub(r"\S+@\S+", " ", text)
    text = re.sub(r"Downloaded from.*?\d{4}", " ", text, flags=re.DOTALL)

    # Remove references
    text = re.split(r"References", text)[0]

    # Clean junk
    text = re.sub(r"[^a-zA-Z0-9.,;%:() ]", " ", text)
    text = re.sub(r"\s+", " ", text)

    return text.strip()


# -----------------------------
# EXTRACT MAIN SECTION
# -----------------------------
def extract_main_section(text):

    text_lower = text.lower()

    for key in ["abstract", "summary"]:
        if key in text_lower:
            idx = text_lower.find(key)
            return text[idx:idx + 1200]

    return text[:1000]


# -----------------------------
# EXTRACTIVE SUMMARY
# -----------------------------
def extractive_summary(text):

    sentences = nltk.sent_tokenize(text)

    selected = []

    for s in sentences:
        if len(s.split()) > 10:
            selected.append(s.strip())

    if not selected:
        return " ".join(sentences[:3])

    return " ".join(selected[:4])


# -----------------------------
# AI SUMMARY
# -----------------------------
def generate_summary(text):

    prompt = f"""
Summarize this medical research paper.

Format:
Objective:
Method:
Results:
Conclusion:

Text:
{text}
"""

    inputs = tokenizer(
        prompt,
        return_tensors="pt",
        truncation=True,
        max_length=512
    )

    inputs = {k: v.to(device) for k, v in inputs.items()}

    outputs = model.generate(
        inputs["input_ids"],
        max_length=150,
        min_length=60,
        num_beams=4,
        early_stopping=True
    )

    return tokenizer.decode(outputs[0], skip_special_tokens=True)


# -----------------------------
# MAIN
# -----------------------------
def summarize_medical_paper(text):

    cleaned = clean_text(text)
    focused = extract_main_section(cleaned)

    extractive = extractive_summary(focused)
    abstractive = generate_summary(focused)

    return extractive, abstractive
