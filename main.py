from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from app.chain import answer

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    subject: str
    question: str

@app.get("/subjects")
def get_subjects():
    return ["Electrical", "Automation", "Electronics", "Mechanical", "Quize"]

@app.post("/chat")
def chat(request: ChatRequest):
    try:
        result = answer(subject=request.subject, question=request.question)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))