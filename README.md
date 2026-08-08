# DjTube - Video Platform

A modern video sharing platform with user authentication, channel management, and social features like likes, comments, and subscriptions.

## Features

- **User Authentication**: Sign up, login, and profile management
- **Video Upload**: Upload videos with custom thumbnails and metadata
- **Video Playback**: HLS streaming for smooth video playback
- **Channel Management**: Create and manage your own channel
- **Social Features**: Like videos, comment on videos, subscribe to channels
- **Guest Access**: Browse and watch videos without login
- **Responsive Design**: Material Design 3 with dark theme
- **File Storage**: MinIO for scalable video storage

## Tech Stack

- **Backend**: FastAPI with async support
- **Frontend**: Vue.js 3 with Vite
- **Database**: PostgreSQL
- **Cache**: Redis
- **Storage**: MinIO (S3-compatible)
- **Task Queue**: Celery for video processing
- **Containerization**: Docker & Docker Compose

## Quick Start

### Production Setup

1. Copy environment variables:
```bash
cp .env.example .env
```

2. Start all services:
```bash
docker-compose -f docker-compose.prod.yaml up --build -d
```

3. Access the application:
- Frontend: http://localhost
- Backend API: http://localhost:8000
- API Documentation: http://localhost:8000/docs
- MinIO Console: http://localhost:9001

### Development Setup

1. Start development environment:
```bash
docker-compose -f docker-compose.dev.yaml up --build
```

2. Access the application:
- Frontend: http://localhost:5173
- Backend API: http://localhost:8000

## Configuration

Key environment variables in `.env`:

- `DB_HOST`, `DB_PORT`, `DB_USER`, `DB_PASSWORD` - Database connection
- `SECRET_KEY` - JWT token secret
- `ALLOWED_ORIGINS` - CORS allowed origins
- `MINIO_ENDPOINT` - MinIO server endpoint
- `VITE_API_URL` - Frontend API URL
- `VITE_MINIO_ENDPOINT` - Frontend MinIO endpoint

## Main Features

### User System
- User registration and login with JWT authentication
- Profile management
- Channel creation per user

### Video Management
- Upload videos with title, description, and channel selection
- Video processing with Celery tasks
- HLS streaming for playback
- Video visibility control (public/private)

### Channel System
- Create channels with custom display name and handle
- Channel avatar and banner images
- Channel statistics (video count, subscriber count)

### Social Features
- Like/unlike videos
- Comment on videos with nested replies
- Subscribe/unsubscribe to channels
- View counts for videos

### Guest Access
- Browse public videos without login
- Watch videos without authentication
- View channel pages
- Login required for likes, comments, and subscriptions

## Project Structure

```
.
├── src/                    # FastAPI backend
│   ├── auth/              # Authentication logic
│   ├── channel/           # Channel management
│   ├── video/             # Video handling
│   ├── worker/            # Celery tasks
│   └── shared/            # Shared utilities
├── frontend/              # Vue.js frontend
│   ├── src/
│   │   ├── components/    # Vue components
│   │   ├── pages/         # Page components
│   │   ├── service/       # API service
│   │   └── stores/        # State management
├── docker-compose.prod.yaml  # Production setup
└── docker-compose.dev.yaml   # Development setup
```

## API Endpoints

Main endpoints include:
- `/api/v1/auth/*` - Authentication
- `/api/v1/videos/*` - Video operations
- `/api/v1/channel/*` - Channel operations
- `/api/v1/videos/{id}/view` - Increment view count
- `/api/v1/videos/{id}/like` - Toggle like
- `/api/v1/videos/{id}/comments` - Comments
- `/api/v1/channel/{id}/subscribe` - Toggle subscription

## License

MIT
