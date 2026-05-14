from fastapi import FastAPI
from pydantic import BaseModel
from app.analyzer import analyze_logs

app = FastAPI()

class LogInput(BaseModel):
    logs: str

@app.get("/")
async def root():
    return {"message": "AI Log Analyzer Running"}

@app.post("/analyze")
async def analyze(log_input: LogInput):

    result = analyze_logs(log_input.logs)

    return result