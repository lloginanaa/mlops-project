import pandas as pd
import pytest

ROW = {
    "tenure": 2, "MonthlyCharges": 89.1, "TotalCharges": "178.2", "SeniorCitizen": 0,
    "gender": "Female", "Partner": "No", "Dependents": "No", "PhoneService": "Yes",
    "MultipleLines": "No", "InternetService": "Fiber optic", "OnlineSecurity": "No",
    "OnlineBackup": "No", "DeviceProtection": "No", "TechSupport": "No",
    "StreamingTV": "Yes", "StreamingMovies": "Yes", "Contract": "Month-to-month",
    "PaperlessBilling": "Yes", "PaymentMethod": "Electronic check", "Churn": "Yes",
}


@pytest.fixture
def small_df():
    # маленький набор из 10 клиентов: 5 уходят, 5 остаются
    rows = []
    for i in range(10):
        row = dict(ROW, customerID=f"id-{i}", tenure=i * 7, TotalCharges=str(i * 100.0))
        if i % 2 == 0:
            row.update(Contract="Two year", Churn="No")
        rows.append(row)
    rows[0]["TotalCharges"] = " "  # как у новых клиентов в настоящих данных
    return pd.DataFrame(rows)
