# FastAPI + Vue.js Boilerplate

A full-stack boilerplate application with FastAPI backend, Vue.js frontend, PostgreSQL database, and Docker configuration for both development and production environments.

## Project Structure

```
.
├── src/                          # FastAPI backend
│   ├── main.py                   # Application entry point
│   ├── shared/                   # Shared utilities
│   │   ├── database.py           # Async PostgreSQL connection
│   │   └── email.py              # Email client
│   ├── routers/                  # API routers
│   │   ├── __init__.py
│   │   ├── health.py             # Health check endpoint
│   │   └── email.py              # Email endpoints
│   └── __init__.py
├── frontend/                     # Vue.js frontend
│   ├── src/
│   │   ├── main.js               # Vue entry point
│   │   └── App.vue               # Main component
│   ├── Dockerfile                # Production build with nginx
│   ├── Dockerfile.dev            # Development build
│   ├── nginx.conf                # Nginx configuration
│   ├── package.json              # Node dependencies
│   ├── vite.config.js            # Vite configuration
│   └── index.html
├── tests/                        # Test suite
│   ├── __init__.py
│   └── test_health.py            # Health check tests
├── Dockerfile                    # Multi-stage FastAPI build
├── docker-compose.dev.yaml       # Development environment
├── docker-compose.prod.yaml      # Production environment
├── requirements.txt              # Python dependencies
├── pytest.ini                    # Pytest configuration
├── .env                          # Environment variables (local)
├── .env.example                  # Environment variables template
├── .gitignore                    # Git ignore rules
└── .dockerignore                 # Docker ignore rules
```

## Features

- **FastAPI Backend**: High-performance async web framework
- **Vue.js Frontend**: Modern reactive UI with Vite
- **PostgreSQL Database**: Relational database with async connection
- **Docker Support**: Containerized application with multi-stage builds
- **Development Environment**: Hot-reload for both backend and frontend
- **Production Environment**: Optimized builds with nginx
- **Async Database**: Using asyncpg for non-blocking database operations
- **Authentication**: JWT token support with python-jose and passlib
- **Database ORM**: SQLAlchemy with Alembic migrations
- **Testing**: Pytest with async support and coverage
- **Code Quality**: Black, flake8, mypy, and isort for linting and formatting
- **Rate Limiting**: slowapi for API rate limiting
- **Background Tasks**: Celery with Redis for async task processing
- **Email Service**: Mailhog for email testing and development
- **Async Email**: Using aiosmtplib for non-blocking email sending

## Prerequisites

- Docker and Docker Compose
- Node.js 20+ (for local development)
- Python 3.11+ (for local development)

## Quick Start

### Development

1. Copy environment variables:
```bash
cp .env.example .env
```

2. Start development environment:
```bash
docker-compose -f docker-compose.dev.yaml up --build
```

3. Access the application:
- Frontend: http://localhost:5173
- Backend API: http://localhost:8000
- API Documentation: http://localhost:8000/docs
- Mailhog Web UI: http://localhost:8025

### Production

1. Set production environment variables in `.env`

2. Start production environment:
```bash
docker-compose -f docker-compose.prod.yaml up --build -d
```

3. Access the application:
- Frontend: http://localhost
- Backend API: http://localhost:8000
- API Documentation: http://localhost:8000/docs
- Mailhog Web UI: http://localhost:8025

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `DB_HOST` | Database host | postgres |
| `DB_PORT` | Database port | 5432 |
| `DB_USER` | Database user | postgres |
| `DB_PASSWORD` | Database password | postgres |
| `DB_NAME` | Database name | mydb |
| `DB_POOL_MIN` | Min pool connections | 5 |
| `DB_POOL_MAX` | Max pool connections | 20 |
| `REDIS_HOST` | Redis host | redis |
| `REDIS_PORT` | Redis port | 6379 |
| `REDIS_PASSWORD` | Redis password | (empty) |
| `REDIS_DB` | Redis database number | 0 |
| `SECRET_KEY` | JWT secret key | (dev-secret-key) |
| `ALGORITHM` | JWT algorithm | HS256 |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | JWT token expiration | 30 |
| `SMTP_HOST` | SMTP server host | mailhog |
| `SMTP_PORT` | SMTP server port | 1025 |
| `SMTP_USER` | SMTP username | (empty) |
| `SMTP_PASSWORD` | SMTP password | (empty) |
| `EMAIL_FROM` | From email address | noreply@example.com |
| `EMAIL_FROM_NAME` | From name | FastAPI App |
| `ALLOWED_ORIGINS` | CORS allowed origins | http://localhost:5173 |
| `VITE_API_URL` | Frontend API URL | http://localhost:8000 |

## Database Connection

The application uses asyncpg for async PostgreSQL connections. The connection pool is managed in `src/shared/database.py` and automatically connects on startup and disconnects on shutdown.

## Email Service

The application uses Mailhog for email testing in development and production. The email client is implemented in `src/shared/email.py` using aiosmtplib for async email sending. Mailhog provides a web UI at http://localhost:8025 to view sent emails.

### Email Endpoints

- `POST /api/v1/email/send` - Send a custom email
- `POST /api/v1/email/verify` - Send a verification email
- `POST /api/v1/email/reset-password` - Send a password reset email

## Docker Images

- **Backend**: Multi-stage build with Python 3.11-slim
- **Frontend**: Multi-stage build with Node 20 and nginx:alpine
- **Database**: PostgreSQL 16-alpine
- **Cache**: Redis 7-alpine

## Development Notes

- Backend uses hot-reload with `--reload` flag
- Frontend uses Vite dev server with hot module replacement
- Database data persists in Docker volumes
- Frontend proxies API requests to backend in development

## Production Notes

- Optimized multi-stage builds for smaller image sizes
- Nginx serves static frontend files
- Health checks for all services
- Automatic restart on failure
- CORS configured for production domains

## Local Development (without Docker)

### Backend
```bash
cd src
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r ../requirements.txt
uvicorn main:app --reload
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

## Testing

Run tests with coverage:
```bash
pytest --cov=src --cov-report=html
```

Run specific test file:
```bash
pytest tests/test_health.py
```

## Code Quality

Format code with Black:
```bash
black src/
```

Sort imports with isort:
```bash
isort src/
```

Lint with flake8:
```bash
flake8 src/
```

Type check with mypy:
```bash
mypy src/
```

## API Endpoints

- `GET /` - Welcome message
- `GET /api/v1/health` - Health check endpoint
- `POST /api/v1/email/send` - Send custom email
- `POST /api/v1/email/verify` - Send verification email
- `POST /api/v1/email/reset-password` - Send password reset email

## License

MIT
