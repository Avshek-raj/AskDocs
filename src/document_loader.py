"""
Document loading module for handling file uploads and parsing
"""
import os
import tempfile
from pathlib import Path
from typing import List
import streamlit as st

from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_core.documents import Document
from .config import SUPPORTED_FILE_TYPES


def load_documents(uploaded_files: List) -> List[Document]:
    """
    Load documents from uploaded files.
    
    Args:
        uploaded_files: List of uploaded file objects from Streamlit
        
    Returns:
        List of Document objects
    """
    documents = []
    
    for uploaded_file in uploaded_files:
        # Save uploaded file temporarily
        with tempfile.NamedTemporaryFile(delete=False, suffix=Path(uploaded_file.name).suffix) as tmp_file:
            tmp_file.write(uploaded_file.getvalue())
            tmp_path = tmp_file.name
        
        try:
            # Load based on file type
            if uploaded_file.name.endswith('.pdf'):
                loader = PyPDFLoader(tmp_path)
                docs = loader.load()
                documents.extend(docs)
            elif uploaded_file.name.endswith('.txt'):
                loader = TextLoader(tmp_path, encoding='utf-8')
                docs = loader.load()
                documents.extend(docs)
            else:
                try:
                    st.warning(f"Unsupported file type: {uploaded_file.name}")
                except:
                    pass  # Streamlit not available
        except Exception as e:
            try:
                st.error(f"Error loading {uploaded_file.name}: {str(e)}")
            except:
                pass  # Streamlit not available
        finally:
            # Clean up temporary file
            if os.path.exists(tmp_path):
                os.unlink(tmp_path)
    
    return documents

