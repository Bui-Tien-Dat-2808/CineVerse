# CineVerse Movie Reservation System

CineVerse is a full-stack web application for discovering movies, viewing showtimes, selecting seats, and managing ticket reservations. The project includes a React and TypeScript frontend and a FastAPI backend with PostgreSQL and Redis.

## Features

- Browse movies, theaters, rooms, and showtimes
- Select seats and create or manage reservations
- User authentication and role-based administration
- Reviews, vouchers, loyalty features, and concessions
- Optional TMDB movie metadata integration
- Interactive API documentation

## Guest-Facing Screenshots

These screenshots were captured from the running application in the customer experience. They show movie discovery, available showtimes, and seat selection. Account-identifying headers and administrative screens are excluded.

### Home page

<p align="center">
  <img src="./docs/screenshots/homepage.png" alt="Movie search and genre filters" width="445" />
</p>

### Available showtimes and seat map

<p align="center">
  <img src="./docs/screenshots/seat-map.png" alt="Seat map and seat categories" width="354" />
</p>

### Checkout and reservation confirmation

<p align="center">
  <img src="./docs/screenshots/checkout.png" alt="Checkout and reservation confirmation" width="354" />
</p>

## Technology Stack

| Area | Technologies |
| --- | --- |
| Frontend | React, TypeScript, Vite, Tailwind CSS |
| Backend | Python 3.11, FastAPI, SQLAlchemy, Alembic |
| Database | PostgreSQL 16 |
| Cache and queue support | Redis 7 |
| Development environment | Docker Compose, pnpm |

## Prerequisites

- Windows 10/11, macOS, or Linux
- Docker Desktop with Docker Compose
- Node.js 20 or later
- pnpm 10.34.3 (the version declared by the frontend project)
- Python 3.11 or later only if running the backend outside Docker

On Windows, run the commands below in PowerShell. Commands for macOS and Linux are provided where they differ.

## Run the Full Application

The Compose file is in `backend/`. It starts the API, PostgreSQL, Redis, and Adminer; it does **not** start the frontend. Run the frontend separately.

### 1. Configure the backend

From the project root:

```powershell
cd backend
Copy-Item .env.example .env
```

Open `backend/.env` and set a unique `SECRET_KEY` (at least 32 characters). A TMDB API key is optional; add one if you want the application to fetch movie data from TMDB. The sample database and administrator credentials in the example file are for local development only.

For macOS/Linux, use `cp .env.example .env` instead of `Copy-Item`.

### 2. Start the backend and supporting services

Keep the terminal in `backend/`:

```powershell
docker compose up --build -d
```

Check service status and, if needed, follow the API logs:

```powershell
docker compose ps
docker compose logs -f app
```

The API applies database migrations during startup. The first startup may take a little longer while Docker builds the image and the database initializes.

### 3. Install and start the frontend

Open a second terminal at the project root:

```powershell
cd frontend
corepack enable
pnpm install --frozen-lockfile
pnpm dev
```

Open **http://localhost:8443** in your browser. Leave both the frontend and backend terminals/services running while using the application.

### 4. Verify the services

| Service | URL |
| --- | --- |
| CineVerse web app | http://localhost:8443 |
| API health check | http://localhost:8000/health |
| Swagger UI | http://localhost:8000/docs |
| ReDoc | http://localhost:8000/redoc |
| Adminer | http://localhost:8080 |

The frontend sends API requests to the backend at `http://localhost:8000` by default.

## Run the Backend Locally (Optional)

Use this option if you want to run FastAPI directly on your machine while keeping PostgreSQL and Redis in Docker. First configure `backend/.env` as described above, then start only the supporting services from `backend/`:

```powershell
docker compose up -d db redis
```

For the locally running API, set these values in `backend/.env` so it connects to the host-published Docker ports:

```dotenv
DATABASE_URL=postgresql+asyncpg://postgres:postgres@localhost:5432/movie_reservation
DATABASE_URL_SYNC=postgresql+psycopg2://postgres:postgres@localhost:5432/movie_reservation
REDIS_URL=redis://localhost:6379/0
```

In another PowerShell terminal:

```powershell
cd backend
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m alembic upgrade head
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

On macOS/Linux, create and activate the virtual environment with:

```bash
python3.11 -m venv .venv
source .venv/bin/activate
```

Then run the same `pip` and `uvicorn` commands. If PowerShell blocks virtual-environment activation, see Microsoft's documentation for the execution policy appropriate to your machine; alternatively, run the environment's Python directly as `.venv\Scripts\python.exe`.

## Local Development Accounts

On a new local database, the backend seeds the administrator account using `ADMIN_EMAIL` and `ADMIN_PASSWORD` from `backend/.env`. The example values are:

```text
Email:    admin@moviereservation.com
Password: Admin@123456
```

Set a private password in `backend/.env` **before the first startup** if you use the administrator account. These defaults are not suitable for production. The application does not replace the password of an administrator that already exists in the database.

## Configuration

Backend settings are loaded from `backend/.env`. Commonly used variables include:

| Variable | Purpose |
| --- | --- |
| `DATABASE_URL` | Async PostgreSQL connection URL |
| `DATABASE_URL_SYNC` | Synchronous PostgreSQL URL used by Alembic |
| `REDIS_URL` | Redis connection URL |
| `SECRET_KEY` | Secret used to sign authentication tokens |
| `ADMIN_EMAIL`, `ADMIN_PASSWORD` | Credentials for the initial local administrator |
| `TMDB_API_KEY` | Optional key for TMDB movie data |
| `VNPAY_TMN_CODE`, `VNPAY_HASH_SECRET` | Optional VNPay sandbox/payment configuration |

The Compose configuration supplies the database and Redis URLs for its containers. Keep credentials and API keys private, and use production-specific values when deploying outside a local development environment.

## Stop the Application

Stop the frontend with `Ctrl+C` in its terminal. To stop the Docker services, run from `backend/`:

```powershell
docker compose down
```

This stops and removes the containers but preserves the named database and Redis volumes. Start the Docker services again with `docker compose up -d`.

## Troubleshooting

- **The API container exits during startup:** Confirm that `backend/.env` exists, Docker Desktop is running, and the database and Redis containers are healthy. Inspect details with `docker compose logs -f app`.
- **A port is already in use:** The application uses ports `5432` (PostgreSQL), `6379` (Redis), `8000` (API), `8080` (Adminer), and `8443` (frontend). Stop the conflicting service or change the corresponding port mapping/configuration.
- **The frontend cannot reach the API:** Check that the backend is available at `http://localhost:8000/health` and that the browser is using `http://localhost:8443`.
- **Movie data is missing:** TMDB synchronization requires a valid `TMDB_API_KEY`. You can still start the application without a key, but TMDB-backed movie imports will not be available.

## Project Structure

```text
.
├── backend/
│   ├── app/                 # FastAPI application, API routes, models, and services
│   ├── alembic/             # Database migrations
│   ├── tests/               # Backend tests
│   ├── docker-compose.yml   # API, PostgreSQL, Redis, and Adminer services
│   └── Dockerfile
├── frontend/
│   ├── src/                 # React application
│   ├── package.json
│   └── vite.config.ts
└── scripts/                 # Database and maintenance utilities
```

## Run Backend Tests

From `backend/`, create and activate a Python virtual environment, then install the development dependencies:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt -r requirements-dev.txt
pytest
```

On macOS/Linux, use `python3.11 -m venv .venv` and `source .venv/bin/activate` instead.

The test configuration in `backend/pyproject.toml` enables coverage reporting by default.

## License

No license file is currently included in this repository.
