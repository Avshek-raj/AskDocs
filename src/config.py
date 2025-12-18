"""
Configuration settings for the RAG chatbot
"""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# LLM Provider Configuration
# Options: "openai" or "ollama"
LLM_PROVIDER = os.getenv("LLM_PROVIDER", "ollama").lower()

# OpenAI Configuration
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-3.5-turbo")

# Ollama Configuration (Local LLM)
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "phi3:mini")  # Lightweight model for local RAG

# Embeddings Configuration
# Options: "openai" or "ollama" or "sentence_transformers"
EMBEDDINGS_PROVIDER = os.getenv("EMBEDDINGS_PROVIDER", "sentence_transformers").lower()
SENTENCE_TRANSFORMERS_MODEL = os.getenv("SENTENCE_TRANSFORMERS_MODEL", "all-MiniLM-L6-v2")

# Model Configuration
DEFAULT_TEMPERATURE = float(os.getenv("TEMPERATURE", "0"))

# Text Splitting Configuration
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200

# Retrieval Configuration
NUM_RETRIEVED_DOCS = 3
NUM_SOURCES_TO_SHOW = 2

# Supported file types
SUPPORTED_FILE_TYPES = ['.pdf', '.txt']

