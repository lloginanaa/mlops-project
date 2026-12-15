import pickle

from src.data import prepare_data
from src.pipeline import build_pipeline


def test_pipeline_predictions(small_df):
    X, y = prepare_data(small_df)
    pipeline = build_pipeline().fit(X, y)
    pred = pipeline.predict(X)
    assert len(pred) == len(X)
    assert set(pred) <= {0, 1}


def test_save_load(small_df, tmp_path):
    X, y = prepare_data(small_df)
    pipeline = build_pipeline().fit(X, y)
    path = tmp_path / "model.pkl"
    with open(path, "wb") as f:
        pickle.dump(pipeline, f)
    with open(path, "rb") as f:
        loaded = pickle.load(f)
    assert (loaded.predict(X) == pipeline.predict(X)).all()
