FROM python:3.11-slim
WORKDIR /app
COPY . /app
RUN chmod +x /app/organizer /app/organizer.py || true
ENTRYPOINT ["/app/organizer"]