# mlops проект: отток клиентов

предсказываем уйдет ли клиент телеком оператора (`Churn`), бинарная классификация.

данные: [Telco Customer Churn](https://github.com/IBM/telco-customer-churn-on-icp4d) (IBM), 7043 клиента, 19 признаков.
лежат в s3: `s3://mlops26-course-bucket/students/lloginanaa/telco_churn.csv`.
загрузить в свой бакет можно скриптом `scripts/upload_to_s3.py`.

модель: LogisticRegression в sklearn Pipeline, на test accuracy 0.806, roc auc 0.842.

## структура

- `notebooks/01_training.ipynb` - чтение из s3, обучение, метрики
- `notebooks/02_pipeline.ipynb` - sklearn Pipeline, сохранение model.pkl
- `src/` - чтение данных, pipeline, скрипт обучения, api
- `docker/` - Dockerfile для обучения и для api
- `compose.yaml` - train + api с общим volume для модели

## переменные s3

скопировать `.env.example` в `.env` и заполнить:
`AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_DEFAULT_REGION`, `S3_ENDPOINT_URL`, `S3_BUCKET`, `S3_KEY`

## запуск

ноутбуки: `pip install -r requirements.txt`, потом 01 и 02 по порядку (python 3.12)

docker (обучение, потом api):

```bash
docker compose up --build
curl -X POST http://localhost:8000/predict -H "Content-Type: application/json" -d @request.json
```
