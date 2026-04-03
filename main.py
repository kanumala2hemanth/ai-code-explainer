from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()   # ✅ THIS LINE IS VERY IMPORTANT

class CodeInput(BaseModel):
    code: str

@app.get("/")
def home():
    return {"message": "AI Code Explainer is running 🚀"}

@app.post("/explain")
def explain_code(input: CodeInput):
    code = input.code

    explanation = f"""
    This code is:

    {code}

    Explanation:
    - It runs line by line
    - It performs the given operation
    - Time complexity depends on loops used
    """

    return {"explanation": explanation}