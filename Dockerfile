FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Create templates directory
RUN mkdir templates

COPY config.py utils.py app.py ./
COPY templates/index.html templates/

EXPOSE 7860

CMD ["python", "app.py"]