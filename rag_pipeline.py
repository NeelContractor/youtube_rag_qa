from youtube_loader import load_transcript
from embed_store import create_vector_store
from retriever import get_relevant_chunks
from llm_chain import generate_answer

def answer_question(video_id, question):
    transcript = load_transcript(video_id)
    vector_store = create_vector_store(transcript)
    context = get_relevant_chunks(vector_store, question)
    answer = generate_answer(context, question)
    return answer