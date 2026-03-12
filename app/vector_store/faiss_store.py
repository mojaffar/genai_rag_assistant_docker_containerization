from langchain_community.vectorstores import FAISS
from app.services.embedding_service import get_embeddings
from app.config import FAISS_INDEX_PATH


def create_vector_store(documents):
    """
    Create FAISS index from documents
    """

    embeddings = get_embeddings()

    vector_store = FAISS.from_documents(
        documents,
        embeddings
    )

    vector_store.save_local(FAISS_INDEX_PATH)

    return vector_store


def load_vector_store():
    """
    Load existing FAISS index
    """

    embeddings = get_embeddings()

    vector_store = FAISS.load_local(
        FAISS_INDEX_PATH,
        embeddings,
        allow_dangerous_deserialization=True
    )

    return vector_store