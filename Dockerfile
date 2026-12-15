FROM python:3.11-slim

WORKDIR /app

RUN pip install --no-cache-dir pandas pytest scipy

COPY . .

CMD ["python", "src/analise_citotoxicidade.py"]