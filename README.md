# GenAI RAG Assistant

FastAPI based Retrieval Augmented Generation assistant.

## Features

- Document ingestion
- FAISS vector search
- HuggingFace embeddings
- OpenAI LLM
- FastAPI REST API
- Docker support

## Run locally

pip install -r requirements.txt

uvicorn app.main:app --reload

## Run with Docker

docker-compose up --build

## Ingest Document

POST /ingest

Upload PDF.

## Chat

POST /chat

{
  "question": "What is the document about?"
}