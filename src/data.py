# чтение данных из s3 и подготовка X, y
import os
from io import BytesIO

import boto3
import pandas as pd

TARGET = "Churn"
NUM_COLS = ["tenure", "MonthlyCharges", "TotalCharges", "SeniorCitizen"]
CAT_COLS = [
    "gender", "Partner", "Dependents", "PhoneService", "MultipleLines", "InternetService",
    "OnlineSecurity", "OnlineBackup", "DeviceProtection", "TechSupport", "StreamingTV",
    "StreamingMovies", "Contract", "PaperlessBilling", "PaymentMethod",
]
FEATURES = NUM_COLS + CAT_COLS


def read_s3_csv(bucket=None, key=None):
    # если bucket/key не передали берем из .env
    bucket = bucket or os.environ["S3_BUCKET"]
    key = key or os.environ["S3_KEY"]
    s3 = boto3.client(
        "s3",
        endpoint_url=os.environ.get("S3_ENDPOINT_URL"),
        region_name=os.environ.get("AWS_DEFAULT_REGION", "ru-central1"),
    )
    obj = s3.get_object(Bucket=bucket, Key=key)
    return pd.read_csv(BytesIO(obj["Body"].read()))


def prepare_data(df):
    df = df.copy()
    # у новых клиентов TotalCharges пустой (пробел) -> NaN, потом заполнит imputer
    df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
    y = (df[TARGET] == "Yes").astype(int)
    X = df[FEATURES]
    return X, y
