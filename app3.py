
from fastapi import FastAPI
from calculator import add, subtract, multiply

app = FastAPI(title="Backend App 3 - Calculator")

@app.get("/")
def home():
    return {
        "message": "Hello from Virtual Environment 3",
        "environment": "venv3",
        "port": 8002
    }

@app.get("/add")
def addition(a: int, b: int):
    return {
        "environment": "venv3",
        "operation": "addition",
        "result": add(a, b)
    }

@app.get("/subtract")
def subtraction(a: int, b: int):
    return {
        "environment": "venv3",
        "operation": "subtraction",
        "result": subtract(a, b)
    }

@app.get("/multiply")
def multiplication(a: int, b: int):
    return {
        "environment": "venv3",
        "operation": "multiplication",
        "result": multiply(a, b)
    }
