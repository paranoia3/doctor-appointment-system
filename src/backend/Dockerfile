# Proof-of-concept image (PA2, component F). Not the production image.
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
ENTRYPOINT ["sh", "-c", "python manage.py migrate --noinput >/dev/null && exec \"$@\"", "--"]
CMD ["python", "-m", "pytest"]
