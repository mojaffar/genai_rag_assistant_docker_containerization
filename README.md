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

# To run locally, follow the steps.

1. Clone the code by using below command:-

git clone git@github.com:mojaffar/genai_rag_assistant_docker_containerization.git

2. Pull the docker from the docker hub by using below command - 

docker pull gudiatm2/rag-assistant:latest

3. export your groq api key like below:-

export GROQ_API_KEY="groq-api-key"

4. Rub below command

mojaffar@mojaffar:~$ docker run -p 8000:8000  -e GROQ_API_KEY="groq-api-key"  -v /home/mojaffar/genai-rag-assistant/data:/app/data rag-assistant

5. Then visit the http://127.0.0.1:8000/, and do the queries, it answers like below

![alt text](<Screenshot from 2026-03-12 13-17-54.png>)
