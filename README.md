# Cloud Blog (DevOps & Azure Final Project)

A Flask-based blog application built to demonstrate automated CI/CD with **Docker**, **Docker Hub**, **Jenkins**, **GitHub Actions**, and **Microsoft Azure App Service**.

## Features
- **Home Feed (`/`)**: Lists posts with `APP_VERSION` indicator.
- **Create Post (`/create`)**: Form (`GET`/`POST`) to add a post.
- **Post Detail (`/post/<id>`)**: Full post view (returns `404` if missing).
- **Health Check (`/health`)**: JSON status endpoint for pipelines and Azure Monitor.

> **Note:** Posts are stored in an in-memory Python list for lab simplicity and reset when the container restarts or redeploys.

## Tech Stack
- Python 3.11+, Flask, Gunicorn, pytest
- Docker & Docker Hub
- Jenkins (Pipeline + `Jenkinsfile`) & GitHub Actions (`.github/workflows/ci-cd.yml`)
- Microsoft Azure App Service (Linux Container) & Azure Monitor

## Run Locally (Windows PowerShell)
```powershell
python -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest -v
python app.py
