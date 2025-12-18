"""
RAG chain module for creating QA chains and processing queries
"""
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.vectorstores import FAISS
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from typing import Dict, Any

from .config import (
    LLM_PROVIDER,
    OPENAI_API_KEY,
    OPENAI_MODEL,
    OLLAMA_BASE_URL,
    OLLAMA_MODEL,
    DEFAULT_TEMPERATURE,
    NUM_RETRIEVED_DOCS,
    NUM_SOURCES_TO_SHOW,
)


def _get_llm():
    """Get LLM instance based on provider configuration."""
    if LLM_PROVIDER == "openai":
        from langchain_openai import ChatOpenAI
        if not OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY is required when using OpenAI provider")
        return ChatOpenAI(
            model=OPENAI_MODEL,
            temperature=DEFAULT_TEMPERATURE,
            openai_api_key=OPENAI_API_KEY
        )
    elif LLM_PROVIDER == "ollama":
        try:
            from langchain_community.chat_models import ChatOllama
            return ChatOllama(
                model=OLLAMA_MODEL,
                base_url=OLLAMA_BASE_URL,
                temperature=DEFAULT_TEMPERATURE
            )
        except ImportError:
            # Fallback to regular Ollama if ChatOllama not available
            from langchain_community.llms import Ollama
            return Ollama(
                model=OLLAMA_MODEL,
                base_url=OLLAMA_BASE_URL,
                temperature=DEFAULT_TEMPERATURE
            )
    else:
        raise ValueError(f"Unsupported LLM provider: {LLM_PROVIDER}")


def create_qa_chain(vector_store: FAISS):
    """
    Create a QA chain using modern LangChain LCEL approach.
    
    Args:
        vector_store: FAISS vector store containing document embeddings
        
    Returns:
        Tuple of (qa_chain, retriever)
    """
    # Create retriever
    retriever = vector_store.as_retriever(search_kwargs={"k": NUM_RETRIEVED_DOCS})
    
    # Create LLM based on provider
    llm = _get_llm()
    
    # Custom prompt template
    prompt_template = """Use the following pieces of context to answer the question at the end. 
    If you don't know the answer, just say that you don't know, don't try to make up an answer.
    
    Context: {context}
    
    Question: {question}
    
    Answer:"""
    
    prompt = ChatPromptTemplate.from_template(prompt_template)
    
    # Format documents function
    def format_docs(docs):
        return "\n\n".join(doc.page_content for doc in docs)
    
    # Create the chain using LCEL
    qa_chain = (
        {
            "context": retriever | format_docs,
            "question": RunnablePassthrough(),
        }
        | prompt
        | llm
        | StrOutputParser()
    )
    
    return qa_chain, retriever


def format_answer_with_sources(answer: str, source_docs: list) -> str:
    """
    Format the answer with source citations.
    
    Args:
        answer: The answer string
        source_docs: List of source documents
        
    Returns:
        Formatted answer string with sources
    """
    formatted_answer = answer
    
    # Add sources to answer with better formatting
    if source_docs:
        formatted_answer += "\n\n---\n\n"
        formatted_answer += "**📚 Sources:**\n\n"
        for i, doc in enumerate(source_docs[:NUM_SOURCES_TO_SHOW], 1):
            page_info = f"Page {doc.metadata.get('page', 'N/A')}" if 'page' in doc.metadata else "Document"
            source_name = doc.metadata.get('source', 'Unknown')
            # Extract filename from source path if available
            if '/' in source_name:
                source_name = source_name.split('/')[-1]
            formatted_answer += f"{i}. **{source_name}**"
            if 'page' in doc.metadata:
                formatted_answer += f" (Page {doc.metadata.get('page')})"
            formatted_answer += "\n"
    
    return formatted_answer

