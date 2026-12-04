# --- STAGE 1: BUILDER ---
FROM python:3.12-slim AS builder

WORKDIR /app

RUN python -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# --- STAGE 2: RUNTIME ---
FROM python:3.12-slim

WORKDIR /app

COPY --from=builder /opt/venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

RUN useradd --create-home appuser

COPY app.py .

USER appuser

EXPOSE 8080

CMD ["python", "app.py"]



# ==============================================================================
# 📌 DOCKERFILE OVERVIEW: Environment, Dependencies & Security Setup
# ==============================================================================
# • Purpose : Installs Python dependencies into a virtual environment and sets 
#             up a non-root user (`appuser`) for secure container execution.
#
# • Line 1  : Uses a lightweight Python 3.12 base image labeled as "builder".
# • Line 3  : Sets /app as the active working directory inside the container.
# • Line 5  : Creates an isolated Python virtual environment at /opt/venv.
# • Line 6  : Updates PATH so python and pip use the virtual environment.
# • Line 8  : Copies requirements.txt into /app to leverage Docker layer caching.
# • Line 9  : Installs Python packages into /opt/venv without saving cache files.
# • Line 11 : Copies the /opt/venv folder from the "builder" stage.
# • Line 12 : Re-applies the virtual environment path to the system PATH.
# • Line 14 : Creates a non-root user (`appuser`) with a home directory so the 
#             app doesn't run with dangerous root privileges in production.
# ==============================================================================
