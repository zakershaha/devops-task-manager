# DevOps Task Manager test app

A simple Task Management API built using Python Flask.

## Features

- Application health check
- Get all tasks
- Add new tasks
- JSON API responses

## Technology Stack

- Python
- Flask
- Git
- GitHub

## Run Locally

### Create virtual environment

python3 -m venv venv

### Activate environment

source venv/bin/activate

### Install dependencies

pip install -r app/requirements.txt

### Run application

python app/app.py

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | Application information |
| GET | /health | Health check |
| GET | /tasks | Get all tasks |
| POST | /tasks | Add new task |
