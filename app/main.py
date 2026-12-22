from fastapi import FastAPI
app = FastAPI(
    title="FinSight AI API",
    description="A fintech analytics backend API",
    version="0.1.0",
)
@app.get("/")
def root():
    return {"message": "FinSight AI API is running"}