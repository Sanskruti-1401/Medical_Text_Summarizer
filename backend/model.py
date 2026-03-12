import nltk
from transformers import PegasusTokenizer, PegasusForConditionalGeneration
from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.text_rank import TextRankSummarizer

nltk.download('punkt')
nltk.download('punkt_tab')

# Load model
model_name = "google/pegasus-pubmed"

tokenizer = PegasusTokenizer.from_pretrained(model_name)
model = PegasusForConditionalGeneration.from_pretrained(model_name)


def extractive_summary(text, sentences=5):

    parser = PlaintextParser.from_string(text, Tokenizer("english"))
    summarizer = TextRankSummarizer()

    summary = summarizer(parser.document, sentences)

    result = ""

    for sentence in summary:
        result += str(sentence) + " "

    return result


def abstractive_summary(text):

    tokens = tokenizer(
        text,
        truncation=True,
        padding="longest",
        return_tensors="pt"
    )

    summary_ids = model.generate(
        tokens["input_ids"],
        max_length=120,
        min_length=30,
        num_beams=4
    )

    summary = tokenizer.decode(summary_ids[0], skip_special_tokens=True)

    return summary


def summarize_medical_paper(text):

    ext = extractive_summary(text)

    abs_sum = abstractive_summary(text[:2000])

    return ext, abs_sum