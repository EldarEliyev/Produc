# Python 3.12 slim image
FROM python:3.12-slim

# İş qovluğu
WORKDIR /app

# Sistem paketləri
RUN apt-get update && apt-get install -y \
    build-essential \
    libpq-dev \
    curl \
    ca-certificates \
    && update-ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# Requirements
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Layihə faylları
COPY . .

# Static faylları collect et (Whitenoise üçün)
RUN python manage.py collectstatic --noinput

# Port aç
EXPOSE 8000

# Gunicorn ilə çalışdır
CMD ["gunicorn", "product_project.wsgi:application", "--bind", "0.0.0.0:8000"]
