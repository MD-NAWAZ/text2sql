import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

DB_URL = os.getenv("DB_URL")
HUGGINGFACE_HUB_API_TOKEN = os.getenv("HUGGINGFACE_HUB_API_TOKEN")
LLM_MODEL = os.getenv("LLM_MODEL")  
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL")
CHROMA_PERSIST_DIR = os.getenv("CHROMA_PERSIST_DIR")
DOCS_PATH = os.getenv("DOCS_PATH")
ALLOWED_TABLES = ["STUDENT","STUDENT_AGE","ADDRESS"]
MAX_ROWS = os.getenv("MAX_ROWS")

