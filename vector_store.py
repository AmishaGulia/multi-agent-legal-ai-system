from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings


embedding_model = HuggingFaceEmbeddings(
    model_name="BAAI/bge-small-en-v1.5"
)


def load_vector_store(path="faiss_index"):
    db = FAISS.load_local(
        path,
        embedding_model,
        allow_dangerous_deserialization=True
    )

    return db