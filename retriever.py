def get_relevant_chunks(vector_store, query):
    docs = vector_store.similarity_search(query, k=4)
    return " ".join([d.page_content for d in docs])