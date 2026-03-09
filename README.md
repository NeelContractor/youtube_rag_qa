# YouTube RAG Question Answering App
A Retrieval-Augmented Generation (RAG) application that allows users to ask questions about a YouTube video.
The app extracts the video transcript, converts it into embeddings, stores them in a vector database, retrieves relevant context, and generates answers using an LLM.

The interface is built with Streamlit, and the RAG pipeline uses LangChain, Ollama, and Chroma.

RAG app (YouTube → transcript → embeddings → vector DB → answer)

## Architecture

The system follows a standard RAG pipeline.

1. User provides a YouTube Video ID and Question
2. Transcript is fetched from YouTube
3. Transcript is split into smaller chunks
4. Each chunk is converted into embeddings
5. Embeddings are stored in a vector database
6. A retriever performs semantic search
7. Relevant chunks are passed to an LLM
8. LLM generates the final answer

```
Flow:

User Query
↓
YouTube Transcript
↓
Text Splitter
↓
Embeddings
↓
Vector Store (Chroma)
↓
Retriever
↓
Prompt + LLM
↓
Answer
```

```
rag_youtube_app/
│
├── app.py                # Streamlit UI
├── rag_pipeline.py       # Main RAG logic
├── youtube_loader.py     # Fetch transcript from YouTube
├── embed_store.py        # Embeddings + vector DB
├── retriever.py          # Retrieval logic
├── llm_chain.py          # Prompt + LLM call
│
├── requirements.txt
```

## Installation

Clone the repository
```
git clone repo_url
cd youtube-rag-app
```
Create a virtual environment
```
python -m venv venv
source venv/bin/activate
```
Install dependencies
```
pip install -r requirements.txt
```

## Example Usage

Input
```
YouTube Video ID: dQw4w9WgXcQ
Question: What is the main topic of the video?
```
Output
```
The video discusses...
```