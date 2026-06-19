from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {
        "message": "Trading Platform Running"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }