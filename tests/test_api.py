import pickle

from fastapi.testclient import TestClient

from src.api import app
from src.data import prepare_data
from src.pipeline import build_pipeline
from tests.conftest import ROW


def test_predict(small_df, tmp_path, monkeypatch):
    X, y = prepare_data(small_df)
    path = tmp_path / "model.pkl"
    with open(path, "wb") as f:
        pickle.dump(build_pipeline().fit(X, y), f)
    monkeypatch.setenv("MODEL_PATH", str(path))

    request = {k: v for k, v in ROW.items() if k != "Churn"}
    request["TotalCharges"] = 178.2
    with TestClient(app) as client:
        response = client.post("/predict", json=request)

    assert response.status_code == 200
    assert response.json()["churn"] in (0, 1)
    assert 0 <= response.json()["probability"] <= 1
