from fastapi import FastAPI
from pydantic import BaseModel
from ask import query_documents

app = FastAPI()

class AskRequest(BaseModel):
    question: str

@app.post("/ask")
def ask_question(payload: AskRequest):
    return query_documents(payload.question)