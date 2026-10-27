
from fastapi import FastAPI

app = FastAPI(
    title="TaskFlow API",
    description="A practical end-to-end DevOps learning project",
    version="0.1.0",
)


@app.get("/")
def root():
    return {
        "message": "Welcome to TaskFlow API",
        "status": "running",
    }


@app.get("/health")
def health():
    return {"status": "ok"}

