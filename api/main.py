from fastapi import FastAPI
from core-logic.classifier import classify_component

app = FastAPI()

@app.post("/classify")
def classify_endpoint(component_data: dict):
    result = classify_component(component_data)
    return result
