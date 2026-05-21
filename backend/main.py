from fastapi import FastAPI
from backend.auth import router as auth_router

app = FastAPI(title="AI Email Assistant MVP")

app.include_router(auth_router, prefix="/auth")

@app.get("/")
def root():
    return {"message": "AI Email Assistant is running"}