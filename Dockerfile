FROM python:3.12-slim
WORKDIR /wine
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY data data
COPY wine.py app.py ./
COPY templates templates
USER 10001
CMD ["sh","-c","exec gunicorn --bind 0.0.0.0:${PORT:-8080} app:app"]
