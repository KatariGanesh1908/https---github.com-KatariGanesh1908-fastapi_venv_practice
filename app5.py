
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "Hello from Virtual Environment 5",
        "environment": "venv5",
        "port": 8004
    }
