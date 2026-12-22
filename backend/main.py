
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from calculator_pkg import add, subtract, multiply, divide

app = FastAPI(
    title="Calculator Backend API",
    description="A beginner example of reusing a custom Python package.",
    version="1.0.0",
)

class CalculationRequest(BaseModel):
    operation: str = Field(description="add, subtract, multiply, or divide")
    a: float
    b: float

@app.get("/")
def home():
    return {"message": "Calculator API is running. Visit /docs to try it."}

@app.post("/calculate")
def calculate(request: CalculationRequest):
    operations = {
        "add": add,
        "subtract": subtract,
        "multiply": multiply,
        "divide": divide,
    }
    operation_name = request.operation.lower().strip()
    if operation_name not in operations:
        raise HTTPException(
            status_code=400,
            detail="Use add, subtract, multiply, or divide.",
        )
    try:
        result = operations[operation_name](request.a, request.b)
    except ZeroDivisionError as error:
        raise HTTPException(status_code=400, detail=str(error))
    return {
        "operation": operation_name,
        "a": request.a,
        "b": request.b,
        "result": result,
    }
