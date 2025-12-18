# Setting Up Local LLM (Ollama)

This guide will help you set up Ollama to use local LLMs instead of OpenAI.

## Step 1: Install Ollama

### macOS
```bash
brew install ollama
```

### Linux
```bash
curl -fsSL https://ollama.com/install.sh | sh
```

### Windows
Download from [https://ollama.com/download](https://ollama.com/download)

## Step 2: Start Ollama Service

```bash
ollama serve
```

This will start the Ollama server on `http://localhost:11434` (default).

## Step 3: Download a Model

Download a lightweight model (recommended for local use):

```bash
# Lightweight models (good for most use cases)
ollama pull llama2          # ~3.8GB
ollama pull mistral         # ~4.1GB
ollama pull codellama       # ~3.8GB

# Smaller models (faster, less capable)
ollama pull phi             # ~1.6GB
ollama pull tinyllama       # ~637MB
```

## Step 4: Configure the Application

Create or update your `.env` file:

```env
# Use Ollama instead of OpenAI
LLM_PROVIDER=ollama
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama2

# Use Ollama for embeddings too (or use sentence_transformers)
EMBEDDINGS_PROVIDER=ollama
# OR use local sentence transformers (no API needed)
# EMBEDDINGS_PROVIDER=sentence_transformers
```

## Step 5: Run the Application

```bash
streamlit run app.py
```

## Available Models

You can change the model by updating `OLLAMA_MODEL` in your `.env` file:

- **llama2** - General purpose, good balance
- **mistral** - High quality, multilingual
- **codellama** - Code-focused
- **phi** - Fast, lightweight
- **tinyllama** - Smallest, fastest

## Embeddings Options

### Option 1: Ollama Embeddings (Recommended)
```env
EMBEDDINGS_PROVIDER=ollama
```
Requires Ollama to be running.

### Option 2: Sentence Transformers (No API needed)
```env
EMBEDDINGS_PROVIDER=sentence_transformers
```
Uses local models, no API required. First run will download the model (~90MB).

## Troubleshooting

### Ollama connection error
- Make sure Ollama is running: `ollama serve`
- Check the base URL matches your Ollama installation
- Verify the model is downloaded: `ollama list`

### Slow responses
- Use smaller models like `phi` or `tinyllama`
- Reduce `NUM_RETRIEVED_DOCS` in config
- Use CPU-optimized models

### Out of memory
- Use smaller models
- Reduce `CHUNK_SIZE` in config
- Close other applications

## Switching Back to OpenAI

To use OpenAI instead, update your `.env`:

```env
LLM_PROVIDER=openai
OPENAI_API_KEY=your_api_key_here
OPENAI_MODEL=gpt-3.5-turbo
EMBEDDINGS_PROVIDER=openai
```

