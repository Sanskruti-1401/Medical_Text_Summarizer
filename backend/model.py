import re
import nltk
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.text_rank import TextRankSummarizer

nltk.download("punkt")

# -----------------------------
# LOAD AI MODEL
# -----------------------------
model_name = "google/flan-t5-base"

tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSeq2SeqLM.from_pretrained(model_name)


# -----------------------------
# CLEAN TEXT
# -----------------------------
def clean_text(text):

    text = text.replace("\n", " ")

    # remove tables
    text = re.sub(r"TABLE\s+\d+.*?(?=TABLE|\Z)", " ", text, flags=re.DOTALL)

    # remove references section
    text = re.split(r"References", text)[0]

    # fix spaced Abstract
    text = re.sub(r"A\s*b\s*s\s*t\s*r\s*a\s*c\s*t", "Abstract", text)

    # remove keywords
    text = re.sub(r"Keywords:.*?(?=\.)", " ", text)

    # remove figure captions
    text = re.sub(r"Figure\s+\d+.*?(?=\.)", " ", text)

    # remove table captions
    text = re.sub(r"Table\s+\d+.*?(?=\.)", " ", text)

    # remove author blocks
    text = re.sub(r"Department of.*?(?=\.)", " ", text)

    # remove equations
    text = re.sub(r"\(.*?=\s*.*?\)", " ", text)

    # remove citation numbers
    text = re.sub(r"\[\d+\]", " ", text)

    # remove broken OCR words like C O V I D
    text = re.sub(r"\b(?:[A-Z]\s){3,}[A-Z]\b", " ", text)

    # remove strange characters but keep numbers
    text = re.sub(r"[^a-zA-Z0-9.,;%:() ]", " ", text)

    # remove extra spaces
    text = re.sub(r"\s+", " ", text)

    return text.strip()


# -----------------------------
# SPLIT LONG TEXT
# -----------------------------
def chunk_text(text, size=350):

    sentences = nltk.sent_tokenize(text)

    chunks = []
    chunk = ""

    for sentence in sentences:

        if len(chunk.split()) + len(sentence.split()) <= size:
            chunk += " " + sentence
        else:
            if chunk.strip():
                chunks.append(chunk.strip())
            chunk = sentence

    if chunk.strip():
        chunks.append(chunk.strip())

    return chunks


# -----------------------------
# EXTRACTIVE SUMMARY
# -----------------------------
def extractive_summary(text, sentences=4):

    sentences_list = nltk.sent_tokenize(text)

    clean_sentences = []

    for s in sentences_list:

        s = s.strip()

        # remove short garbage sentences
        if len(s.split()) < 12:
            continue

        # remove equation lines
        if "=" in s or "Eq" in s or "∑" in s:
            continue

        # remove figure/table captions
        if "Figure" in s or "Table" in s:
            continue

        # remove numeric table junk
        if len(re.findall(r"\d", s)) > 8:
            continue

        # remove weird OCR like N o r m a l
        if re.search(r"(?:[A-Za-z]\s){4,}", s):
            continue

        # remove affiliation lines
        if "Department" in s or "University" in s:
            continue

        clean_sentences.append(s)

    cleaned_text = " ".join(clean_sentences)

    parser = PlaintextParser.from_string(cleaned_text, Tokenizer("english"))
    summarizer = TextRankSummarizer()

    summary = summarizer(parser.document, sentences)

    result = " ".join(str(s) for s in summary)

    return result.strip()


# -----------------------------
# GENERATE AI SUMMARY
# -----------------------------
def generate_summary(text):

    prompt = "Summarize this research paper clearly and briefly: " + text

    inputs = tokenizer(
        prompt,
        return_tensors="pt",
        truncation=True,
        max_length=512
    )

    outputs = model.generate(
        inputs["input_ids"],
        max_length=120,
        min_length=40,
        num_beams=5,
        repetition_penalty=2.5,
        no_repeat_ngram_size=3,
        early_stopping=True
    )

    return tokenizer.decode(outputs[0], skip_special_tokens=True)


# -----------------------------
# ABSTRACTIVE SUMMARY
# -----------------------------
def abstractive_summary(text):

    chunks = chunk_text(text)

    summaries = []

    for chunk in chunks:

        if len(chunk.split()) < 40:
            continue

        summaries.append(generate_summary(chunk))

    combined = " ".join(summaries)

    final_summary = generate_summary(combined)

    return final_summary


# -----------------------------
# MAIN FUNCTION
# -----------------------------
def summarize_medical_paper(text):

    text = clean_text(text)

    extractive = extractive_summary(text)

    abstractive = abstractive_summary(text)

    return extractive, abstractive