# api: при старте загружает model.pkl и отдает предсказания
import os
import pickle
from contextlib import asynccontextmanager

import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel


@asynccontextmanager
async def lifespan(app):
    model_path = os.environ.get("MODEL_PATH", "artifacts/model.pkl")
    with open(model_path, "rb") as f:
        app.state.model = pickle.load(f)
    yield


app = FastAPI(title="churn api", lifespan=lifespan)


class Client(BaseModel):
    tenure: int
    MonthlyCharges: float
    TotalCharges: float
    SeniorCitizen: int
    gender: str
    Partner: str
    Dependents: str
    PhoneService: str
    MultipleLines: str
    InternetService: str
    OnlineSecurity: str
    OnlineBackup: str
    DeviceProtection: str
    TechSupport: str
    StreamingTV: str
    StreamingMovies: str
    Contract: str
    PaperlessBilling: str
    PaymentMethod: str


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/predict")
def predict(client: Client):
    df = pd.DataFrame([client.model_dump()])
    proba = app.state.model.predict_proba(df)[0, 1]
    return {"churn": int(proba >= 0.5), "probability": round(float(proba), 3)}
