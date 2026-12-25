
from fastapi import FastAPI
from calculator import add, subtract, multiply

app = FastAPI(title="Backend App 2 - Calculator")

@app.get("/")
def home():
    return {
        "message": "Hello from Virtual Environment 2",
        "environment": "venv2",
        "port": 8001
    }


@app.get("/subtract")
def subtraction(a: int, b: int):
    return {
        "environment": "venv2",
        "operation": "subtraction",
        "result": subtract(a, b)
    }
