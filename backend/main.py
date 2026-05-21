from fastapi import FastAPI

app = FastAPI(title="AI Email Assistant MVP")

@app.get("/")
def root():
    return {"message": "AI Email Assistant is running"}