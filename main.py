from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from agent import ai_agent
import json

app = FastAPI(title="RadiationGuardian AI")

# CORS (required for browser)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True,
)

@app.get("/")
def root():
    return {"message": "RadiationGuardian AI backend is running"}

@app.post("/analyze")
async def analyze(data: dict):
    return ai_agent(data)

@app.get("/history")
def get_history():
    with open("history.json", "r") as f:
        return json.load(f)
