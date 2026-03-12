import os

from app.utils.document_loader import load_and_split_document
from app.vector_store.faiss_store import create_vector_store
from app.config import DOCS_PATH
from app.config import DATA_PATH


def ingest_all_documents():

    all_docs = []

    if not os.path.exists(DATA_PATH):
        print("Docs folder not found")
        return

    files = os.listdir(DATA_PATH)

    if len(files) == 0:
        print("No documents found")
        return

    for file in files:

        if file.endswith(".pdf"):

            path = os.path.join(DATA_PATH, file)

            docs = load_and_split_document(path)

            all_docs.extend(docs)

    if len(all_docs) > 0:

        create_vector_store(all_docs)

        print("Documents indexed successfully")

    else:
        print("No valid documents to index")