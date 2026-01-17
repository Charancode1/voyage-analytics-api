FROM python:3.12-slim
WORKDIR /app

COPY app.py /app/
COPY end_to_end_travel_cost_model_v2.pkl /app/

RUN pip install --no-cache-dir flask scikit-learn joblib numpy pandas

EXPOSE 5000
CMD ["python", "app.py"]
