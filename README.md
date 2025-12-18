# AskDocks

A Retrieval-Augmented Generation (RAG) based document chatbot built with Streamlit. Upload documents and ask questions about their content using AI-powered retrieval and generation.

## Features

- 📄 **Document Upload**: Support for PDF and TXT files
- 🔍 **Intelligent Retrieval**: Uses FAISS vector store for efficient document search
- 🤖 **AI-Powered Answers**: Supports both OpenAI GPT models and local LLMs (Ollama)
- 🔒 **Privacy-First**: Option to run completely locally with Ollama (no API keys needed)
- 💬 **Chat Interface**: Interactive chat UI built with Streamlit
- 📚 **Source Citation**: Shows which parts of documents were used to answer questions
- ⚙️ **Flexible Configuration**: Easy switching between OpenAI and local LLMs

## Prerequisites

- Python 3.8 or higher
- **Option 1:** OpenAI API key (for cloud-based LLM)
- **Option 2:** Ollama installed locally (for local LLM - recommended for privacy)

## Installation & Setup

### For macOS

1. **Install Python** (if not already installed):
   ```bash
   # Check if Python is installed
   python3 --version
   
   # If not installed, install via Homebrew
   brew install python3
   ```

2. **Install Ollama** (for local LLM):
   ```bash
   brew install ollama
   ```

3. **Clone or navigate to the project directory**:
   ```bash
   cd AskDocs
   ```

4. **Create a virtual environment** (recommended):
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

5. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

6. **Set up Ollama** (if using local LLM):
   ```bash
   # Start Ollama service (in a separate terminal)
   ollama serve
   
   # Download the phi3:mini model (lightweight, ~2.3GB)
   ollama pull phi3:mini
   ```

7. **Configure environment variables**:
   Create a `.env` file in the project root:
   ```bash
   # Create .env file
   touch .env
   ```
   
   Add the following content (for local LLM):
   ```env
   LLM_PROVIDER=ollama
   OLLAMA_MODEL=phi3:mini
   EMBEDDINGS_PROVIDER=sentence_transformers
   ```
   
   Or for OpenAI:
   ```env
   LLM_PROVIDER=openai
   OPENAI_API_KEY=your_actual_api_key_here
   OPENAI_MODEL=gpt-3.5-turbo
   EMBEDDINGS_PROVIDER=openai
   ```

### For Windows

1. **Install Python**:
   - Download Python 3.8+ from [python.org](https://www.python.org/downloads/)
   - During installation, check "Add Python to PATH"
   - Verify installation:
     ```cmd
     python --version
     ```

2. **Install Ollama** (for local LLM):
   - Download from [ollama.com/download](https://ollama.com/download)
   - Run the installer
   - Ollama will start automatically

3. **Open Command Prompt or PowerShell**:
   ```cmd
   # Navigate to project directory
   cd AskDocs
   ```

4. **Create a virtual environment** (recommended):
   ```cmd
   python -m venv venv
   venv\Scripts\activate
   ```

5. **Install Python dependencies**:
   ```cmd
   pip install -r requirements.txt
   ```

6. **Set up Ollama** (if using local LLM):
   ```cmd
   # Ollama should be running automatically
   # If not, start it from Start Menu or run:
   ollama serve
   
   # Download the phi3:mini model (in a new terminal)
   ollama pull phi3:mini
   ```

7. **Configure environment variables**:
   Create a `.env` file in the project root:
   ```cmd
   # Create .env file (using Notepad or any text editor)
   notepad .env
   ```
   
   Add the following content (for local LLM):
   ```env
   LLM_PROVIDER=ollama
   OLLAMA_MODEL=phi3:mini
   EMBEDDINGS_PROVIDER=sentence_transformers
   ```
   
   Or for OpenAI:
   ```env
   LLM_PROVIDER=openai
   OPENAI_API_KEY=your_actual_api_key_here
   OPENAI_MODEL=gpt-3.5-turbo
   EMBEDDINGS_PROVIDER=openai
   ```

## Running the Application

### macOS

1. **Activate virtual environment** (if using one):
   ```bash
   source venv/bin/activate
   ```

2. **Ensure Ollama is running** (if using local LLM):
   ```bash
   # In a separate terminal window
   ollama serve
   ```

3. **Run the Streamlit app**:
   ```bash
   streamlit run app.py
   ```

4. **Open your browser**:
   - The app will automatically open at `http://localhost:8501`
   - If not, manually navigate to the URL shown in the terminal

### Windows

1. **Activate virtual environment** (if using one):
   ```cmd
   venv\Scripts\activate
   ```

2. **Ensure Ollama is running** (if using local LLM):
   - Ollama should be running automatically
   - If not, start it from Start Menu or run `ollama serve` in a separate Command Prompt

3. **Run the Streamlit app**:
   ```cmd
   streamlit run app.py
   ```

4. **Open your browser**:
   - The app will automatically open at `http://localhost:8501`
   - If not, manually navigate to the URL shown in the terminal

## Using the Application

1. **Upload Documents**:
   - Click "Browse files" in the sidebar
   - Select PDF or TXT files (you can select multiple files)
   - Click "🚀 Load & Process Documents"

2. **Wait for Processing**:
   - Documents will be processed and indexed
   - You'll see a success message when ready

3. **Start Chatting**:
   - Type your question in the chat input at the bottom
   - Press Enter or click send
   - Get AI-powered answers based on your documents
   - Sources are automatically cited

4. **Example Questions**:
   - "What is the main topic of this document?"
   - "Summarize the key points"
   - "Explain the concept of [topic]"
   - "What does the document say about [subject]?"

## How It Works

1. **Document Loading**: Uploaded PDF/TXT files are loaded and parsed
2. **Text Chunking**: Documents are split into smaller chunks (1000 characters with 200 overlap)
3. **Embedding**: Text chunks are converted to vector embeddings using OpenAI's embedding model
4. **Vector Store**: Embeddings are stored in a FAISS vector database for fast similarity search
5. **Retrieval**: When you ask a question, relevant chunks are retrieved based on semantic similarity
6. **Generation**: The retrieved context and your question are sent to GPT-3.5-turbo to generate an answer

## Project Structure

```
AskDocs/
├── app.py                    # Main Streamlit application
├── src/                      # Source modules
│   ├── __init__.py          # Package initialization
│   ├── config.py            # Configuration settings
│   ├── document_loader.py   # Document loading and parsing
│   ├── vector_store.py      # Vector store creation and embeddings
│   └── rag_chain.py         # RAG chain and QA processing
├── requirements.txt          # Python dependencies
├── .env                      # Environment variables (create this)
├── .gitignore               # Git ignore file
├── SETUP_LOCAL_LLM.md       # Detailed Ollama setup guide
└── README.md                # This file
```

## Customization

You can customize the chatbot by modifying configuration in `src/config.py`:

- **Chunk size**: Change `CHUNK_SIZE` and `CHUNK_OVERLAP` constants
- **Number of retrieved documents**: Modify `NUM_RETRIEVED_DOCS` constant
- **LLM model**: Change `DEFAULT_MODEL` constant (e.g., "gpt-4", "gpt-3.5-turbo")
- **Temperature**: Adjust `DEFAULT_TEMPERATURE` parameter for more/less creative responses
- **Number of sources to show**: Modify `NUM_SOURCES_TO_SHOW` constant

Alternatively, you can modify the respective modules:
- `src/document_loader.py` - Add support for new file types
- `src/vector_store.py` - Change embedding or chunking strategies
- `src/rag_chain.py` - Customize the prompt template or chain type

## Troubleshooting

### Common Issues

**"Please set OPENAI_API_KEY"**
- Make sure you've created a `.env` file in the project root
- Verify the API key is correctly set in the `.env` file
- Restart the Streamlit app after creating/updating `.env`

**Import errors**
- Ensure all dependencies are installed: `pip install -r requirements.txt`
- Make sure you're using the correct Python version (3.8+)
- Try reinstalling: `pip install --upgrade -r requirements.txt`

**Ollama connection errors** (macOS/Windows)
- Make sure Ollama is running: `ollama serve` (macOS) or check Windows services
- Verify Ollama is accessible: `ollama list` should show your models
- Check the base URL in `.env` matches your Ollama installation (default: `http://localhost:11434`)

**File loading errors**
- Check that uploaded files are valid PDF or TXT files
- Ensure files are not corrupted or password-protected
- Try with smaller files first to test

**Model not found errors**
- Verify the model is downloaded: `ollama list`
- Download the model: `ollama pull phi3:mini`
- Check the model name in `.env` matches the downloaded model

**Port already in use**
- Streamlit uses port 8501 by default
- Change the port: `streamlit run app.py --server.port 8502`
- Or stop other Streamlit instances

**Slow performance**
- Use smaller models (phi3:mini instead of larger models)
- Reduce `NUM_RETRIEVED_DOCS` in `src/config.py`
- Use `sentence_transformers` for embeddings instead of Ollama embeddings

## License

This project is open source and available for personal and commercial use.

## Acknowledgments

Built with:
- [Streamlit](https://streamlit.io/) - Web framework
- [LangChain](https://www.langchain.com/) - LLM framework
- [OpenAI](https://openai.com/) - Embeddings and LLM
- [FAISS](https://github.com/facebookresearch/faiss) - Vector similarity search

