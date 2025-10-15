
import os
from pathlib import Path

# ---------- Paths to your LOCAL models (already downloaded) ----------
# Update these to the actual folders on your laptop.
GOEMOTIONS_MODEL_DIR = os.getenv("GOEMOTIONS_MODEL_DIR", r"C:\Users\T8595\Documents\MINDLENS\BERT_FINE_TURNED_EMOTION_DECTION_USING_TEXT")
SPACY_MODEL_DIR      = os.getenv("SPACY_MODEL_DIR",      r"C:\Users\T8595\Documents\MINDLENS\spacy_model_context")
SBERT_MODEL_DIR      = os.getenv("SBERT_MODEL_DIR",      r"C:\Users\T8595\Documents\MINDLENS\bert_model_offilne")
WHISPER_MODEL_DIR    = os.getenv("WHISPER_MODEL_DIR",    r"C:\Users\T8595\Documents\MINDLENS\models\small")
SUICIDE_MODEL_PATH   = os.getenv("SUICIDE_MODEL_PATH",   r"C:\Users\T8595\Documents\MINDLENS\sucide_detection\suicide_detection_model.h5")
SUICIDE_TOKENIZER_PATH = os.getenv("SUICIDE_TOKENIZER_PATH", r"C:\Users\T8595\Documents\MINDLENS\sucide_detection\tokenizer.pickle")

# ---------- Storage backend ----------
# Options: 'chroma' or 'faiss'
VECTOR_STORE = os.getenv("VECTOR_STORE", "faiss")

# Data dirs-
DATA_DIR = Path(os.getenv("DATA_DIR", str(Path.cwd() / "data")))
CHROMA_DIR = DATA_DIR / "db"
FAISS_INDEX_PATH = DATA_DIR / "faiss_index.faiss"
FAISS_META_JSONL = DATA_DIR / "faiss_meta.jsonl"
ENTRIES_JSONL     = DATA_DIR / "entries.jsonl"
IMAGES_DIR        = Path(os.getenv("IMAGES_DIR", str(Path.cwd() / "data" / "images")))

# ---------- Optional LLM summarization ----------
# Choose: 'ollama', 'openai', 'gemini', or 'none'
LLM_BACKEND = os.getenv("LLM_BACKEND", "gemini")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.1")  # if using local ollama
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-1.5-flash")

# API keys (if you use cloud LLMs)
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "AIzaSyC0-yGHrttMCdG_GyxEPT8XRcxWpw9Fj")

# App settings
APP_TITLE = "MindLens — AI‑Powered Digital Diary"
ABOUT_TEXT = os.getenv("ABOUT_TEXT", """
MindLens is your private, AI‑powered digital diary. It detects emotions, tags context,
stores embeddings for powerful search, and lets you query your life with RAG.
Built by <your name>. Replace this text from the About page.
"""
)
