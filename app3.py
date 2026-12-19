
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "Hello from Virtual Environment 3",
        "environment": "venv3",
        "port": 8002
    }
