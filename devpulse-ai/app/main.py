
from fastapi import FastAPI

app = FastAPI(
    title="DevPulse AI Service",
    description="Local AI-powered incident analysis",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to DevPulse AI Service"
    }


@app.get("/health")
def health():
    return {
        "status": "UP",
        "service": "DevPulse AI"
    }
