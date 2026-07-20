from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.shared.database import database, create_tables
from src.routers import health 
from src.routers import email as EmailRouter 
from src.auth.routes import auth as AuthRouter
from src.auth.routes import user as UserRouter
from src.auth.models import user, password, email  # Import models to register them with Base
import os

app = FastAPI(
    title="FastAPI + Vue.js Boilerplate",
    description="A boilerplate application with FastAPI backend and Vue.js frontend",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=os.getenv("ALLOWED_ORIGINS", "http://localhost:5173").split(","),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(health.router, prefix="/api/v1", tags=["health"])
app.include_router(EmailRouter.router, prefix="/api/v1/email", tags=["email"])
app.include_router(AuthRouter.router, prefix="/api/v1/auth", tags=["auth"])
app.include_router(UserRouter.router, prefix="/api/v1/users", tags=["users"])


@app.on_event("startup")
async def startup():
    await database.connect()
    await create_tables()
    print("Database tables created successfully")


@app.on_event("shutdown")
async def shutdown():
    await database.disconnect()


@app.get("/")
async def root():
    return {"message": "Welcome to FastAPI + Vue.js Boilerplate"}
