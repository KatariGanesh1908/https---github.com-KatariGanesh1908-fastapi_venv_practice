from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "Hello from Virtual Environment 2",
        "environment": "venv2",
        "port": 8001
    }