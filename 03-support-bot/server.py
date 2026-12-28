from fastapi import FastAPI
from pydantic import BaseModel
from pipeline import handle_request, log

app = FastAPI()

class AskRequest(BaseModel):
    question: str

@app.post("/ask")
def ask(request: AskRequest):
    reply = handle_request(request.question)
    return {"answer": reply}

@app.get("/log")
def get_log():
    return log

