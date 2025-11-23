# disease-prediction-service/Dockerfile
FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# system deps for building some packages
RUN apt-get update && apt-get install -y --no-install-recommends build-essential \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --upgrade pip
RUN pip install --no-cache-dir -r requirements.txt

# copy code
COPY app ./app
COPY *.py ./

ENV PORT=8080
EXPOSE 8080

# Start with uvicorn (adjust if you use Flask)
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8080"]
