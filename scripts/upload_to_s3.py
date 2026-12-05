"""Загрузка локального CSV в S3-совместимое хранилище.

Пример: python scripts/upload_to_s3.py data/raw/telco_churn.csv
Бакет и ключ берутся из переменных S3_BUCKET и S3_KEY (или из --bucket/--key).
"""
import argparse
import os

import boto3
from dotenv import load_dotenv


def main():
    load_dotenv()
    parser = argparse.ArgumentParser(description="Загрузить CSV в S3")
    parser.add_argument("file", help="Путь к локальному файлу")
    parser.add_argument("--bucket", default=os.getenv("S3_BUCKET"))
    parser.add_argument("--key", default=os.getenv("S3_KEY"))
    args = parser.parse_args()

    missing = [n for n in ["AWS_ACCESS_KEY_ID", "AWS_SECRET_ACCESS_KEY"] if not os.getenv(n)]
    if missing or not args.bucket or not args.key:
        parser.error(f"Не заданы переменные: {missing or ''} bucket={args.bucket} key={args.key}")

    s3 = boto3.client(
        "s3",
        endpoint_url=os.getenv("S3_ENDPOINT_URL") or None,
        region_name=os.getenv("AWS_DEFAULT_REGION", "ru-central1"),
    )
    s3.upload_file(args.file, args.bucket, args.key)
    size = s3.head_object(Bucket=args.bucket, Key=args.key)["ContentLength"]
    print(f"Загружено: s3://{args.bucket}/{args.key} ({size} байт)")


if __name__ == "__main__":
    main()
