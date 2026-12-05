# обучение для docker: читаем из s3, обучаем pipeline, сохраняем model.pkl
import os
import pickle
from pathlib import Path

from sklearn.metrics import accuracy_score, f1_score, roc_auc_score
from sklearn.model_selection import train_test_split

from src.data import prepare_data, read_s3_csv
from src.pipeline import build_pipeline

if __name__ == "__main__":
    out_dir = Path(os.environ.get("ARTIFACTS_DIR", "artifacts"))

    df = read_s3_csv()
    X, y = prepare_data(df)
    print("данные:", X.shape)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, stratify=y, random_state=42
    )
    pipeline = build_pipeline()
    pipeline.fit(X_train, y_train)

    y_pred = pipeline.predict(X_test)
    print("accuracy", round(accuracy_score(y_test, y_pred), 3))
    print("f1      ", round(f1_score(y_test, y_pred), 3))
    print("roc auc ", round(roc_auc_score(y_test, pipeline.predict_proba(X_test)[:, 1]), 3))

    out_dir.mkdir(parents=True, exist_ok=True)
    with open(out_dir / "model.pkl", "wb") as f:
        pickle.dump(pipeline, f)
    print("модель сохранена:", out_dir / "model.pkl")
