
from fastapi import FastAPI

from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "Hello from Virtual Environment 1",
        "environment": "venv1",
        "port": 8000
    }