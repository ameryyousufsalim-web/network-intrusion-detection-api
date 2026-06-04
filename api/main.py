import joblib
import pandas as pd

from fastapi import FastAPI
from pydantic import BaseModel


MODEL_PATH = "models/intrusion_detection_model.pkl"

app = FastAPI(
    title="Network Intrusion Detection API",
    description="A machine learning API for detecting suspicious network connections.",
    version="1.0.0"
)

model = joblib.load(MODEL_PATH)


class NetworkConnection(BaseModel):
    duration: int
    protocol: str
    service: str
    src_bytes: int
    dst_bytes: int
    failed_logins: int
    connection_count: int
    same_srv_rate: float


@app.get("/")
def home():
    return {
        "message": "Network Intrusion Detection API is running."
    }


@app.post("/predict")
def predict(connection: NetworkConnection):
    input_data = pd.DataFrame([connection.model_dump()])

    prediction = model.predict(input_data)[0]

    if prediction == 1:
        label = "Suspicious"
    else:
        label = "Normal"

    return {
        "prediction": int(prediction),
        "label": label
    }