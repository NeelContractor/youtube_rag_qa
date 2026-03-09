from langchain_ollama import ChatOllama

llm = ChatOllama(model="qwen3:0.6b")

def generate_answer(context, question):
    prompt = f"""
    You are a helpful assistant.
    Answer ONLY from the provided transcript context.
    If the context is insufficient, just say you don't know.

    Context:
    {context}

    Question:
    {question}
    """

    return llm.invoke(prompt).content
