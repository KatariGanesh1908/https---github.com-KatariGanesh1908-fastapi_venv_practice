
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "Hello from Virtual Environment 4",
        "environment": "venv4",
        "port": 8003
    }
