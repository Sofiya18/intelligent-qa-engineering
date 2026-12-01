FROM python:3.12-slim
WORKDIR /app
COPY llm_eval /app/llm_eval
RUN pip install --no-cache-dir -r llm_eval/requirements-live.txt && useradd -m runner
USER runner
CMD ["python","-m","pytest","llm_eval","-q"]
