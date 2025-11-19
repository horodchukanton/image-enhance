# Stage 1: Build the frontend
FROM node:18-alpine AS frontend-builder
WORKDIR /app/frontend
COPY frontend/package.json frontend/package-lock.json ./
RUN npm install
COPY frontend/ ./
RUN npm run build

# Stage 2: Build and run the backend
FROM python:3.13-slim
RUN apt-get update && apt-get install -y libgl1 libglib2.0-0
WORKDIR /app
RUN pip install uv
COPY pyproject.toml ./
RUN uv pip sync --system pyproject.toml
COPY backend/ ./backend/
COPY --from=frontend-builder /app/frontend/build ./frontend/build

EXPOSE 8000
CMD ["uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", "8000"]
