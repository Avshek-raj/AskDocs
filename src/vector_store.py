"""
Vector store module for creating embeddings and FAISS vector stores
"""
import os
import streamlit as st

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from typing import List

from .config import (
    EMBEDDINGS_PROVIDER,
    OPENAI_API_KEY,
    OLLAMA_BASE_URL,
    SENTENCE_TRANSFORMERS_MODEL,
    CHUNK_SIZE,
    CHUNK_OVERLAP,
)


def _get_embeddings():
    """Get embeddings instance based on provider configuration."""
    if EMBEDDINGS_PROVIDER == "openai":
        from langchain_openai import OpenAIEmbeddings
        if not OPENAI_API_KEY:
            error_msg = "OPENAI_API_KEY is required when using OpenAI embeddings"
            try:
                st.error(error_msg)
                st.stop()
            except:
                raise ValueError(error_msg)
        return OpenAIEmbeddings(openai_api_key=OPENAI_API_KEY)
    
    elif EMBEDDINGS_PROVIDER == "ollama":
        from langchain_community.embeddings import OllamaEmbeddings
        return OllamaEmbeddings(
            model="llama2",  # Embedding model
            base_url=OLLAMA_BASE_URL
        )
    
    elif EMBEDDINGS_PROVIDER == "sentence_transformers":
        from langchain_community.embeddings import HuggingFaceEmbeddings
        return HuggingFaceEmbeddings(
            model_name=SENTENCE_TRANSFORMERS_MODEL
        )
    
    else:
        raise ValueError(f"Unsupported embeddings provider: {EMBEDDINGS_PROVIDER}")


def create_vector_store(documents: List[Document]) -> FAISS:
    """
    Create vector store from documents.
    
    Args:
        documents: List of Document objects to process
        
    Returns:
        FAISS vector store
    """
    # Split documents into chunks
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        length_function=len,
    )
    chunks = text_splitter.split_documents(documents)
    
    # Create embeddings based on provider
    embeddings = _get_embeddings()
    vector_store = FAISS.from_documents(chunks, embeddings)
    
    return vector_store

