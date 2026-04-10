
FROM python:3.9-slim

WORKDIR /app

COPY gestion_recursos.py .

RUN pip install boto3 flask

CMD ["python", "gestion_recursos.py"]
