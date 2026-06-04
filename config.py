import os
from dotenv import load_dotenv

load_dotenv()

DEEPINFRA_API_KEY = os.getenv("DEEPINFRA_API_KEY")
DEEPINFRA_BASE_URL = "https://api.deepinfra.com/v1/openai"
MODEL_NAME = "meta-llama/Meta-Llama-3.1-8B-Instruct-Turbo"

PDF_PATH = "API Documentation Partial.pdf"
CHROMA_DB_PATH = "chroma_db"
COLLECTION_NAME = "upwork_api_docs"

CHUNK_SIZE = 500
CHUNK_OVERLAP = 50
TOP_K = 8

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"