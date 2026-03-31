# Medical Text Summarizer

## 📖 About

A powerful web application for automatically summarizing medical papers and documents using both extractive and abstractive summarization techniques. This tool leverages advanced NLP models to process medical texts and PDFs efficiently. The application combines state-of-the-art transformer models with an intuitive user interface to make medical literature analysis faster and more accessible.

## 📸 Screenshots

### Application Interface
![Screenshot 1](Sceenshots/Screenshot%202026-03-31%20182928.png)

### Summarization Results
![Screenshot 2](Sceenshots/Screenshot%202026-03-31%20185349.png)

### PDF Upload Feature
![Screenshot 3](Sceenshots/Screenshot%202026-03-31%20185708.png)

## 🎯 Features

- **Extractive Summarization**: Identifies and extracts the most important sentences from the source text
- **Abstractive Summarization**: Generates new summary text that captures the key information
- **PDF Support**: Upload and summarize PDF documents directly
- **User-Friendly Interface**: Clean, intuitive web interface for easy text input
- **Real-time Processing**: Fast summarization powered by FLAN-T5 model

## 📚 Libraries Used

**Backend Libraries:**
- **FastAPI** - Modern, fast Python web framework for building APIs
- **Transformers** - FLAN-T5 model for abstractive summarization
- **Sumy** - Python library for extractive summarization
- **PyMuPDF (fitz)** - PDF text extraction and manipulation
- **Uvicorn** - ASGI server for running FastAPI applications
- **PyTorch** - Deep learning framework for model inference
- **NLTK** - Natural Language Toolkit for text preprocessing

**Frontend Libraries:**
- **HTML5** - Markup language for web content
- **CSS3** - Styling and responsive design
- **Vanilla JavaScript** - Client-side interactivity without external frameworks

## 📁 Project Structure

```
Text_summarization/
├── backend/
│   ├── app.py                 # FastAPI application
│   ├── model.py               # Summarization model implementation
│   ├── requirements.txt        # Python dependencies
│   └── app/
│       ├── __init__.py
│       ├── main.py
│       └── model.py
├── frontend/
│   ├── index.html             # Main webpage
│   ├── script.js              # Frontend logic
│   └── style.css              # Styling
├── Sceenshots/                # Application screenshots
└── README.md
```

## 🛠️ Tech Stack

**Backend:**
- FastAPI - Modern Python web framework
- Transformers - FLAN-T5 model for abstractive summarization
- Sumy - Extractive summarization
- PyMuPDF - PDF text extraction
- Uvicorn - ASGI server

**Frontend:**
- HTML5
- CSS3
- JavaScript (Vanilla)

## 📚 API Endpoints

### 1. Home Endpoint
- **URL**: `GET /`
- **Response**: Confirmation message that the API is running

### 2. Summarize Text
- **URL**: `POST /summarize`
- **Request Body**:
  ```json
  {
    "text": "Your medical text here..."
  }
  ```
- **Response**:
  ```json
  {
    "extractive_summary": "...",
    "abstractive_summary": "..."
  }
  ```

### 3. Upload and Summarize PDF
- **URL**: `POST /upload_pdf`
- **Request**: Multipart form data with PDF file
- **Response**:
  ```json
  {
    "extractive_summary": "...",
    "abstractive_summary": "..."
  }
  ```

##  Usage Guide

1. **For Direct Text**:
   - Enter or paste your medical text in the text area
   - Click the "Summarize" button
   - View both extractive and abstractive summaries

2. **For PDF Files**:
   - Use the PDF upload option
   - Select your medical PDF document
   - The application will extract text and provide summaries

## 🔧 Dependencies

All dependencies are listed in `backend/requirements.txt`:
- fastapi
- uvicorn
- transformers
- torch
- sentencepiece
- sumy
- nltk
- protobuf
- PyMuPDF

## ⚙️ Configuration

- **Backend Port**: 8000 (configurable in uvicorn command)
- **Frontend Port**: 8000 (or as configured in your server)
- **Model**: FLAN-T5 (automatically downloaded on first use)

## 🐛 Troubleshooting

### ASGI App Import Error
Make sure your backend is running from the correct directory:
```bash
cd backend
uvicorn app.main:app --reload
```

### HuggingFace Hub Warning
Set the `HF_TOKEN` environment variable for faster downloads (optional):
```bash
set HF_TOKEN=your_token_here  # Windows
export HF_TOKEN=your_token_here  # Linux/Mac
```

### CORS Issues
The backend is configured with CORS enabled, so frontend requests should work. If issues persist, check the browser console for specific errors.


