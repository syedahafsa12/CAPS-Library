from fastapi import FastAPI
from pydantic import BaseModel
import logging

app = FastAPI(title="triage-agent", version="1.0.0")
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "triage-agent"}

@app.get("/")
async def root():
    return {"message": "Welcome to triage-agent"}
