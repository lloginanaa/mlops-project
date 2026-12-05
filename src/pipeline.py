# pipeline: предобработка + модель
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from src.data import CAT_COLS, NUM_COLS


def build_pipeline(C=1.0):
    # числовые: пропуски медианой + масштаб, категориальные: one hot
    preprocessor = ColumnTransformer([
        ("num", Pipeline([
            ("impute", SimpleImputer(strategy="median")),
            ("scale", StandardScaler()),
        ]), NUM_COLS),
        ("cat", OneHotEncoder(handle_unknown="ignore"), CAT_COLS),
    ])
    return Pipeline([
        ("prepare", preprocessor),
        ("model", LogisticRegression(C=C, max_iter=1000)),
    ])
