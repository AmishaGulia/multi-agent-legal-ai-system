from app.graph.state import LegalState
from app.rag.vector_store import load_vector_store


vector_db = load_vector_store()


def retrieval_agent(state: LegalState):
    query = state["query"]

    docs = vector_db.similarity_search(query, k=3)

    retrieved_docs = [doc.page_content for doc in docs]

    return {
        "retrieved_docs": retrieved_docs
    } 