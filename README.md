# Docker Flask Postgres

A beginner-friendly DevOps portfolio project that shows how to containerize a Python Flask API and run it together with a PostgreSQL database using Docker Compose.

The goal of this project is to demonstrate a realistic local development setup: one application container, one database container, environment-based configuration, database initialization, persistent storage, CI validation, and basic API testing with `curl`.

## Project Overview

This project contains a small Flask REST API for managing users. The API connects to PostgreSQL and provides endpoints to check application health, list users, and create new users.

It is intentionally simple, but it follows practices that are useful in real DevOps work:

- The application is packaged into a Docker image.
- PostgreSQL runs as a separate service.
- Docker Compose starts the full stack with one command.
- Environment variables are used for configuration.
- The database is initialized automatically with `init.sql`.
- A health check ensures the app waits until PostgreSQL is ready.
- GitHub Actions validates the project on every push and pull request.

## Technology Stack

| Technology | Purpose |
| --- | --- |
| Python 3.12 | Application runtime |
| Flask | REST API framework |
| Gunicorn | Python WSGI application server |
| PostgreSQL 16 | Relational database |
| psycopg2 | PostgreSQL driver for Python |
| Docker | Application containerization |
| Docker Compose | Multi-container orchestration |
| GitHub Actions | CI workflow for validation |
| SQL | Database schema initialization |

## Architecture Overview

```text
Client / curl
     |
     v
Flask API container
     |
     v
PostgreSQL container
     |
     v
Docker volume: postgres_data
```

The Flask container exposes port `5000` to the host machine. The PostgreSQL container stores data in a named Docker volume, so database data can persist between container restarts.

Docker Compose creates an internal network automatically. The Flask app connects to PostgreSQL by using the service name `postgres` as the database host.

The application container runs Flask through Gunicorn, which is closer to how Python web applications are usually served in containerized environments.

## Project Structure

```text
Docker_Flask_Postgres/
|-- app.py
|-- docker-compose.yml
|-- Dockerfile
|-- .github/
|   `-- workflows/
|       `-- ci.yml
|-- init.sql
|-- requirements.txt
|-- .env.example
|-- .dockerignore
|-- .gitignore
`-- README.md
```

## API Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | `/health` | Returns application health status |
| GET | `/users` | Returns all users from PostgreSQL |
| POST | `/users` | Adds a new user to PostgreSQL |

## Getting Started

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd Docker_Flask_Postgres
```

### 2. Create an environment file

```bash
cp .env.example .env
```

Example environment variables:

```env
APP_PORT=5000
POSTGRES_PORT=5432
POSTGRES_DB=flask_db
POSTGRES_USER=flask_user
POSTGRES_PASSWORD=flask_password
```

### 3. Build and start the containers

```bash
docker compose up --build
```

The API will be available at:

```text
http://localhost:5000
```

## Usage Examples

Check application health:

```bash
curl http://localhost:5000/health
```

Get all users:

```bash
curl http://localhost:5000/users
```

Create a new user:

```bash
curl -X POST http://localhost:5000/users \
  -H "Content-Type: application/json" \
  -d '{"name": "Charlie Brown", "email": "charlie@example.com"}'
```

Expected result: the API returns the created user with an `id`, `name`, `email`, and `created_at` timestamp.

## Useful Docker Commands

Run the project:

```bash
docker compose up --build
```

Run the project in the background:

```bash
docker compose up -d --build
```

View running containers:

```bash
docker compose ps
```

View logs:

```bash
docker compose logs -f
```

View logs for one service:

```bash
docker compose logs app
docker compose logs postgres
```

Stop containers:

```bash
docker compose down
```

Stop containers and remove the PostgreSQL volume:

```bash
docker compose down -v
```

## Continuous Integration

This repository includes a GitHub Actions workflow at `.github/workflows/ci.yml`.

The CI pipeline runs on pushes and pull requests to the `main` branch. It performs the following checks:

- Installs Python dependencies
- Checks Python syntax
- Validates the Docker Compose configuration
- Builds the Docker image

This gives a basic safety check that the project structure, application dependencies, and container build are working before changes are merged.

## Troubleshooting

### Port is already in use

If port `5000` or `5432` is already used on your machine, update `.env`:

```env
APP_PORT=5001
POSTGRES_PORT=5433
```

Then restart the project:

```bash
docker compose up --build
```

### Database changes in init.sql are not applied

PostgreSQL runs files from `/docker-entrypoint-initdb.d/` only when the database volume is created for the first time.

To recreate the database from `init.sql`, run:

```bash
docker compose down -v
docker compose up --build
```

### Flask app cannot connect to PostgreSQL

Check that all services are running:

```bash
docker compose ps
```

Then check logs:

```bash
docker compose logs app
docker compose logs postgres
```

The app uses `postgres` as the database host because `postgres` is the service name inside `docker-compose.yml`.

### Duplicate email error

The `email` column is unique. If you send a `POST /users` request with an existing email, the API returns an error.

Use a different email address in the request body.

## What I Learned

In this project, I practiced:

- Building a simple Flask API
- Connecting Python code to a PostgreSQL database
- Writing a basic SQL initialization script
- Creating a Dockerfile for a Python application
- Running an app and database together with Docker Compose
- Passing configuration with environment variables
- Using Docker volumes for database persistence
- Running the Flask app with Gunicorn inside a container
- Adding a basic GitHub Actions CI pipeline
- Testing API endpoints with `curl`
- Reading logs and troubleshooting container startup issues

## How This Project Demonstrates DevOps Skills

This project demonstrates core Junior DevOps skills in a practical way:

- **Containerization:** The Flask application is packaged into a reproducible Docker image.
- **Container security basics:** The container runs the application as a non-root user.
- **Multi-service orchestration:** Docker Compose manages both the API and database services.
- **Service networking:** The app communicates with PostgreSQL over the internal Compose network.
- **Configuration management:** Environment variables keep configuration separate from source code.
- **Database initialization:** `init.sql` creates the required table and seed data automatically.
- **Health checks:** PostgreSQL readiness is checked before the application starts.
- **CI/CD basics:** GitHub Actions validates Python syntax, Docker Compose configuration, and image builds.
- **Operational debugging:** Logs, container status, ports, and volumes can be inspected with Docker commands.
- **Documentation:** The README explains setup, usage, troubleshooting, and learning outcomes clearly.

## Notes

This project is designed for local development and portfolio demonstration. It keeps the architecture simple on purpose, making it easy to understand, run, and explain during an interview.
