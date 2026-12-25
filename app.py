
from fastapi import FastAPI
from calculator import add, subtract, multiply
from fastapi import FastAPI, HTTPException

app = FastAPI(title="Backend App 1 - Calculator")

@app.get("/")
def home():
    return {
        "message": "Hello from Virtual Environment 1",
        "environment": "venv1",
        "port": 8000
    }

@app.get("/add")
def addition(a: int, b: int):
    return {
        "environment": "venv1",
        "operation": "addition",
        "result": add(a, b)
    }

@app.get("/subtract")
def subtraction(a: int, b: int):
    return {
        "environment": "venv1",
        "operation": "subtraction",
        "result": subtract(a, b)
    }
    
@app.get("/multiply")
def multiplication(a: int, b: int):
    return {
        "environment": "venv1",
        "operation": "multiplication",
        "result": multiply(a, b)
    }
    
@app.get("/divide")
def division(a: float, b: float):
    if b == 0:
        raise HTTPException(
            status_code=400,
            detail="Cannot divide by zero"
        )

    return {
        "environment": "venv1",
        "operation": "division",
        "result": a / b
    }