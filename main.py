import pickle
import pandas as pd
import uvicorn
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Diabetes Prediction API")

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="127.0.0.1",
        port=8002,
        reload=True
    )


class PredictionRequest(BaseModel):
    glucose: float = Field(..., ge=0)
    blood_pressure: float = Field(..., ge=0)
    insulin: float = Field(..., ge=0)
    bmi: float = Field(..., ge=0)
    age: int = Field(..., ge=1)


class PredictionResponse(BaseModel):
    prediction: int
    risk_label: str
    probability: float


try:
    with open("model/diabetes_model.pkl", "rb") as file:
        model = pickle.load(file)
except Exception as error:
    model = None
    print(f"Gagal memuat model: {error}")


@app.get("/")
def home():
    return {"message": "Diabetes Prediction API is running"}


@app.post("/predict", response_model=PredictionResponse)
def predict_diabetes(request: PredictionRequest):
    if model is None:
        raise HTTPException(status_code=500, detail="Model belum tersedia.")

    input_data = pd.DataFrame([{
        "Glucose": request.glucose,
        "BloodPressure": request.blood_pressure,
        "Insulin": request.insulin,
        "BMI": request.bmi,
        "Age": request.age
    }])

    probability = float(model.predict_proba(input_data)[0][1])
    prediction = 1 if probability >= 0.5 else 0

    if probability >= 0.7:
        risk_label = "Risiko Tinggi"
    elif probability >= 0.4:
        risk_label = "Risiko Sedang"
    else:
        risk_label = "Risiko Rendah"

    return {
        "prediction": prediction,
        "risk_label": risk_label,
        "probability": round(probability, 4)
    }