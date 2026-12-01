FROM python:3.13-slim

WORKDIR /app

COPY plot_agent.py .
COPY plot_service.py .

RUN pip install --no-cache-dir fastapi uvicorn google-genai

EXPOSE 8001

CMD ["uvicorn", "plot_service:app", "--host", "0.0.0.0", "--port", "8001"]
