from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.shared.database import database, create_tables
from src.shared.minio import create_bucket,download_from_minio
from src.auth.routes.email import router as EmailRouter
from src.auth.routes import auth as AuthRouter
from src.auth.routes import user as UserRouter
from src.channel.routes.channel import router as ChannelRouter
from src.video.routes.video import router as VideoRouter
from src.auth.models import user, password, email
from src.channel.models import channel
from src.channel.models.subscription import Subscription  # Import models to register them with Base
from src.video.models.video import Video  # Import models to register them with Base
from src.video.models.comments import Comment  # Import models to register them with Base
from src.video.models.reaction import VideoReaction  # Import models to register them with Base
from src.shared.broker import get_channel
import uuid
import os
import json

app = FastAPI(
    title="FastAPI + Vue.js Boilerplate",
    description="A boilerplate application with FastAPI backend and Vue.js frontend",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=os.getenv("ALLOWED_ORIGINS", "http://localhost:5173").split(","),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(EmailRouter, prefix="/api/v1", tags=["email"])
app.include_router(AuthRouter.router, prefix="/api/v1/auth", tags=["auth"])
app.include_router(UserRouter.router, prefix="/api/v1/users", tags=["users"])
app.include_router(ChannelRouter,prefix='/api/v1')
app.include_router(VideoRouter,prefix='/api/v1')


@app.on_event("startup")
async def startup():
    await database.connect()
    await create_tables()
    print("Database tables created successfully")
    create_bucket("channels")
    create_bucket("videos")


@app.on_event("shutdown")
async def shutdown():
    await database.disconnect()


@app.get("/")
async def root():
    return {"message": "Welcome to FastAPI + Vue.js Boilerplate"}

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    try:
        # Test database connection
        await database.fetchrow("SELECT 1")
        return {
            "status": "healthy",
            "database": "connected"
        }
    except Exception as e:
        return {
            "status": "unhealthy",
            "database": "disconnected",
            "error": str(e)
        }



@app.get("/video_process/{video_id}")
async def process(video_id: uuid.UUID):

    task_id = str(uuid.uuid4())

    message = {
        "task_id": task_id,
        "video_id": str(video_id)
    }

    rabbitmq_channel = get_channel()
    if rabbitmq_channel:
        rabbitmq_channel.basic_publish(
            exchange="",
            routing_key="video_processing",
            body=json.dumps(message).encode()
        )
    else:
        print("Failed to publish message to RabbitMQ")

    return {
        "task_id": task_id,
        "status": "queued"
    }