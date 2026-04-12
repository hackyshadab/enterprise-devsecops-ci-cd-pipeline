FROM python:3.12-alpine3.21

WORKDIR /app

RUN apk update && apk upgrade --no-cache

RUN addgroup --system appgroup && adduser --system appuser --ingroup appgroup

COPY app/requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY app/ .

RUN chown -R appuser:appgroup /app

USER appuser

EXPOSE 5000

CMD ["python", "app.py"]


