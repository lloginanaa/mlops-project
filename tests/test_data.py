from io import BytesIO
from unittest.mock import patch

from src.data import FEATURES, prepare_data, read_s3_csv


def test_prepare_data(small_df):
    X, y = prepare_data(small_df)
    assert list(X.columns) == FEATURES
    assert len(X) == len(y) == 10
    assert set(y) == {0, 1}
    assert X["TotalCharges"].dtype == float


def test_read_s3_csv(small_df):
    csv = small_df.to_csv(index=False).encode()
    with patch("src.data.boto3.client") as client:  # вместо настоящего s3
        client.return_value.get_object.return_value = {"Body": BytesIO(csv)}
        df = read_s3_csv("bucket", "file.csv")
    client.return_value.get_object.assert_called_once_with(Bucket="bucket", Key="file.csv")
    assert df.shape == small_df.shape
