FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy all application files
COPY app.py .
COPY config.py .
COPY models.py .
COPY database.py .
COPY data_access.py .
COPY controllers/ ./controllers/
COPY services/ ./services/
COPY routes/ ./routes/

EXPOSE 5000

CMD ["python", "app.py"]

