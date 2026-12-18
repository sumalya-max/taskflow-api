
# 1. Start with an official Python image
FROM python:3.12-slim

# 2. Set the working directory inside the container
WORKDIR /app

# 3. Disable Python's creation of .pyc files
ENV PYTHONDONTWRITEBYTECODE=1

# 4. Display Python logs immediately
ENV PYTHONUNBUFFERED=1

# 5. Copy the dependency list into the container
COPY requirements.txt .

# 6. Install the Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# 7. Copy the application code
COPY app/ ./app/

# 8. Copy Alembic configuration
COPY alembic.ini .

# 9. Copy database migration files
COPY migrations/ ./migrations/

# 10. Document the application port
EXPOSE 8000

# 11. Start the FastAPI application
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
