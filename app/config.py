import os
from dotenv import load_dotenv

load_dotenv()

# folder where uploaded docs go
DATA_PATH = "data/"

# folder where your source PDFs exist
DOCS_PATH = "docs/"

# FAISS index location
FAISS_INDEX_PATH = "data/faiss_index"

# LLM API key
GROQ_API_KEY = os.getenv("GROQ_API_KEY")