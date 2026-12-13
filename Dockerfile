FROM python:3.12-slim AS python
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app
COPY pyproject.toml ./
COPY apps/__init__.py apps/__init__.py
COPY packages ./packages
# Copy Python apps only: frontend has its own image.
COPY apps/api ./apps/api
COPY apps/bot ./apps/bot
COPY migrations ./migrations
COPY alembic.ini ./
RUN pip install --no-cache-dir . && useradd --create-home starter
USER starter
CMD ["uvicorn", "apps.api.main:app", "--host", "0.0.0.0", "--port", "8000", "--no-access-log"]
