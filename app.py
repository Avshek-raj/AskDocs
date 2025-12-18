"""
Main Streamlit application for AskDocks
"""
import streamlit as st

from src import load_documents, create_vector_store, create_qa_chain, format_answer_with_sources
from src.config import SUPPORTED_FILE_TYPES

# Page configuration
st.set_page_config(
    page_title="AskDocks",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state
if "vector_store" not in st.session_state:
    st.session_state.vector_store = None
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "documents_loaded" not in st.session_state:
    st.session_state.documents_loaded = False

# Modern CSS styling
st.markdown("""
    <style>
    /* Main container styling */
    .main .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }
    
    /* Header styling */
    .main-header {
        font-size: 3rem;
        font-weight: 700;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        text-align: center;
        margin-bottom: 1rem;
        padding: 1rem 0;
    }
    
    .sub-header {
        text-align: center;
        color: #6b7280;
        font-size: 1.1rem;
        margin-bottom: 2rem;
    }
    
    /* Sidebar styling */
    .css-1d391kg {
        padding-top: 2rem;
    }
    
    /* Chat message styling */
    .stChatMessage {
        padding: 1rem;
        border-radius: 12px;
        margin-bottom: 1rem;
    }
    
    /* Button styling */
    .stButton > button {
        width: 100%;
        border-radius: 8px;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
    }
    
    /* File uploader styling */
    .uploadedFile {
        background-color: #f3f4f6;
        border-radius: 8px;
        padding: 0.5rem;
        margin: 0.5rem 0;
    }
    
    /* Info boxes */
    .info-box {
        background: linear-gradient(135deg, #667eea15 0%, #764ba215 100%);
        border-left: 4px solid #667eea;
        padding: 1rem;
        border-radius: 8px;
        margin: 1rem 0;
    }
    
    /* Status badges */
    .status-badge {
        display: inline-block;
        padding: 0.25rem 0.75rem;
        border-radius: 12px;
        font-size: 0.875rem;
        font-weight: 600;
        margin: 0.25rem;
    }
    
    .status-active {
        background-color: #10b981;
        color: white;
    }
    
    .status-inactive {
        background-color: #6b7280;
        color: white;
    }
    
    /* Hide Streamlit menu but keep header visible for sidebar toggle */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* Keep header visible so sidebar toggle button is accessible */
    header {
        visibility: visible !important;
    }
    
    /* Ensure sidebar toggle button is always visible */
    header button[title="View app source"],
    header button[aria-label="View app source"] {
        display: none;
    }
    
    /* Custom scrollbar */
    ::-webkit-scrollbar {
        width: 8px;
    }
    
    ::-webkit-scrollbar-track {
        background: #f1f1f1;
    }
    
    ::-webkit-scrollbar-thumb {
        background: #888;
        border-radius: 4px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: #555;
    }
    </style>
""", unsafe_allow_html=True)


def render_sidebar():
    """Render the sidebar with file upload and controls."""
    with st.sidebar:
        # Sidebar header
        st.markdown("### 📄 Document Management")
        st.markdown("---")
        
        # File upload section
        st.markdown("**Upload Documents**")
        uploaded_files = st.file_uploader(
            "Choose files to upload",
            type=SUPPORTED_FILE_TYPES,
            accept_multiple_files=True,
            label_visibility="collapsed",
            help="Upload PDF or TXT files to query"
        )
        
        if uploaded_files:
            st.info(f"📎 {len(uploaded_files)} file(s) selected")
            for file in uploaded_files:
                st.caption(f"• {file.name}")
        
        # Load button
        load_button = st.button("🚀 Load & Process Documents", type="primary", use_container_width=True)
        
        if load_button:
            if uploaded_files:
                with st.spinner("🔄 Processing documents..."):
                    try:
                        # Load documents
                        documents = load_documents(uploaded_files)
                        
                        if documents:
                            # Create vector store
                            vector_store = create_vector_store(documents)
                            st.session_state.vector_store = vector_store
                            st.session_state.documents_loaded = True
                            st.session_state.chat_history = []
                            st.success(f"✅ Successfully processed {len(documents)} document(s)!")
                            st.balloons()
                        else:
                            st.error("❌ No documents were loaded. Please check your files.")
                    except Exception as e:
                        st.error(f"❌ Error: {str(e)}")
            else:
                st.warning("⚠️ Please upload at least one document.")
        
        st.markdown("---")
        
        # Status section
        st.markdown("### 📊 Status")
        if st.session_state.documents_loaded:
            st.success("✅ **Ready to Chat**")
            st.caption("Documents are loaded and indexed")
            
            if st.button("🗑️ Clear Chat History", use_container_width=True):
                st.session_state.chat_history = []
                st.rerun()
        else:
            st.info("👆 Upload documents to get started")
            st.caption("No documents loaded yet")
        
        st.markdown("---")
        
        # About section
        st.markdown("### ℹ️ About")
        st.markdown("""
        **AskDocks** uses Retrieval-Augmented Generation to answer questions about your documents.
        
        **Features:**
        - 📄 PDF & TXT support
        - 🔍 Semantic search
        - 💬 Interactive chat
        - 📚 Source citations
        """)
        
        # Footer
        st.markdown("---")
        st.caption("Built with Streamlit & LangChain")


def render_chat_interface():
    """Render the main chat interface."""
    # Chat container with custom styling
    chat_container = st.container()
    
    with chat_container:
        # Display chat history
        if st.session_state.chat_history:
            for role, message in st.session_state.chat_history:
                with st.chat_message(role):
                    if role == "user":
                        st.markdown(f"**You:** {message}")
                    else:
                        # Parse and display assistant message with better formatting
                        st.markdown(message)
        else:
            # Welcome message when no chat history
            st.markdown("""
            <div style="text-align: center; padding: 3rem; color: #6b7280;">
                <h3>👋 Welcome!</h3>
                <p>Start a conversation by asking a question about your documents.</p>
                <p style="font-size: 0.9rem; margin-top: 1rem;">
                    <strong>Example questions:</strong><br>
                    • What is the main topic of the document?<br>
                    • Summarize the key points<br>
                    • Explain the concept of...
                </p>
            </div>
            """, unsafe_allow_html=True)
    
    # Chat input with placeholder
    user_question = st.chat_input(
        "Ask a question about your documents...",
        key="chat_input"
    )
    
    if user_question:
        # Add user message to chat history
        st.session_state.chat_history.append(("user", user_question))
        
        # Get answer from QA chain
        with st.chat_message("assistant"):
            with st.spinner("🤔 Thinking..."):
                try:
                    qa_chain, retriever = create_qa_chain(st.session_state.vector_store)
                    
                    # Get answer
                    answer = qa_chain.invoke(user_question)
                    
                    # Get source documents using invoke() (newer LangChain API)
                    source_docs = retriever.invoke(user_question)
                    
                    # Format answer with sources
                    formatted_answer = format_answer_with_sources(answer, source_docs)
                    
                    st.markdown(formatted_answer)
                    st.session_state.chat_history.append(("assistant", formatted_answer))
                    
                except Exception as e:
                    error_msg = f"❌ **Error:** {str(e)}"
                    st.error(error_msg)
                    st.session_state.chat_history.append(("assistant", error_msg))
        
        st.rerun()


def main():
    """Main application function."""
    # Main header
    st.markdown('<h1 class="main-header">📚 AskDocks</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Ask questions about your documents using AI-powered retrieval</p>', unsafe_allow_html=True)
    
    # Render sidebar
    render_sidebar()
    
    # Main content area
    col1, col2, col3 = st.columns([1, 20, 1])
    with col2:
        # Check if documents are loaded
        if not st.session_state.documents_loaded:
            st.markdown("""
            <div style="text-align: center; padding: 4rem 2rem; background: linear-gradient(135deg, #667eea15 0%, #764ba215 100%); border-radius: 16px; margin: 2rem 0;">
                <h2 style="color: #667eea; margin-bottom: 1rem;">📄 No Documents Loaded</h2>
                <p style="color: #6b7280; font-size: 1.1rem; margin-bottom: 2rem;">
                    Upload documents from the sidebar to start asking questions
                </p>
                <p style="color: #9ca3af;">
                    👈 Use the sidebar to upload PDF or TXT files
                </p>
            </div>
            """, unsafe_allow_html=True)
            return
        
        # Render chat interface
        render_chat_interface()


if __name__ == "__main__":
    main()
