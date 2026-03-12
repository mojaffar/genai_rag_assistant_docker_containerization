from fastapi import FastAPI
from fastapi.templating import Jinja2Templates
from fastapi.requests import Request

from app.api.routes_chat import router as chat_router
from app.api.routes_ingest import router as ingest_router

app = FastAPI()

app.include_router(chat_router)
app.include_router(ingest_router)

templates = Jinja2Templates(directory="templates")


@app.get("/")
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})