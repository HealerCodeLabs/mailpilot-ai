from fastapi import FastAPI
from backend.auth import router as auth_router
from backend.routes.email_routes import router as email_router

app = FastAPI(title="AI Email Assistant MVP")

app.include_router(auth_router, prefix="/auth")
app.include_router(email_router)

@app.get("/")
def root():
    return {"message": "AI Email Assistant is running"}