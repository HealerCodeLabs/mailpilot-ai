from fastapi import FastAPI
from backend.routes.auth import router as auth_router
from backend.routes.email_routes import router as email_router
from backend.routes.summarize_routes import router as summarize_router
from backend.routes.classify_routes import router as classify_router
from backend.routes.draft_routes import router as draft_router
from backend.routes.send_routes import router as send_router

app = FastAPI(title="AI Email Assistant MVP")

app.include_router(auth_router, prefix="/auth")
app.include_router(email_router)
app.include_router(summarize_router, prefix="/ai")
app.include_router(classify_router, prefix="/ai")
app.include_router(draft_router, prefix="/ai")
app.include_router(send_router, prefix="/ai")

@app.get("/")
def root():
    return {"message": "AI Email Assistant is running"}