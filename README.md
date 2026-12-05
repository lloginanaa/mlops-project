# mlops проект: отток клиентов

## задача

бинарная классификация: предсказать уйдет ли клиент телеком оператора (`Churn` = Yes/No).

данные: [Telco Customer Churn](https://github.com/IBM/telco-customer-churn-on-icp4d) от IBM, 7043 клиента, 19 признаков
(договор, услуги, платежи, демография). лежат в s3 (yandex object storage).

модель: логистическая регрессия в sklearn Pipeline. на test accuracy 0.806, f1 0.604, roc auc 0.842.

## структура

```
notebooks/
  01_training.ipynb    обучение: чтение из s3, предобработка руками, модель, метрики
  02_pipeline.ipynb    то же через sklearn Pipeline, сохранение и загрузка model.pkl
src/
  data.py              чтение csv из s3, подготовка X и y
  pipeline.py          Pipeline (ColumnTransformer + LogisticRegression)
  train.py             обучение для docker, сохраняет model.pkl
  api.py               FastAPI сервис
scripts/
  upload_to_s3.py      загрузка csv в s3
docker/
  Dockerfile.train     образ для обучения
  Dockerfile.api       образ для api
  requirements.txt
compose.yaml           train + api, общий volume с моделью
request.json           пример запроса к api
```

## переменные окружения

ключи в репозиторий не попадают. скопируйте шаблон и впишите свои значения:

```bash
cp .env.example .env
```

| переменная | что это |
|---|---|
| AWS_ACCESS_KEY_ID | ключ доступа к s3 |
| AWS_SECRET_ACCESS_KEY | секретный ключ |
| AWS_DEFAULT_REGION | `ru-central1` |
| S3_ENDPOINT_URL | `https://storage.yandexcloud.net` |
| S3_BUCKET | бакет, например `mlops26-course-bucket` |
| S3_KEY | путь к csv, например `students/lloginanaa/telco_churn.csv` |

## данные

датасет уже лежит в `s3://mlops26-course-bucket/students/lloginanaa/telco_churn.csv`.
если нужно положить его в свой бакет:

```bash
mkdir -p data/raw
curl -L -o data/raw/telco_churn.csv https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/master/data/Telco-Customer-Churn.csv
python scripts/upload_to_s3.py data/raw/telco_churn.csv
```

## запуск ноутбуков

нужен python 3.12

```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
jupyter notebook
```

запускать по порядку `01_training.ipynb`, `02_pipeline.ipynb` (Run All).

## docker

нужен docker и заполненный `.env`.

обучение (читает данные из s3, сохраняет model.pkl в volume `model-data`):

```bash
docker compose up --build train
```

обучение + api (api стартует после того как train успешно закончится):

```bash
docker compose up --build
```

проверка api:

```bash
curl http://localhost:8000/health

curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d @request.json
```

ответ:

```json
{"churn": 1, "probability": 0.784}
```

документация api: http://localhost:8000/docs

остановить: `docker compose down` (с `-v` удалит и volume с моделью)
