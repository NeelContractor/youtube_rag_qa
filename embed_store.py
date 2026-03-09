from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
# from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_text_splitters import RecursiveCharacterTextSplitter

def create_vector_store(text):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    docs = splitter.create_documents([text])
    embeddings = OllamaEmbeddings(model="all-minilm")
    db = Chroma.from_documents(docs, embeddings)
    return db