from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.shared.database import database
from src.routers import health, email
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
app.include_router(email.router, prefix="/api/v1/email", tags=["email"])


@app.on_event("startup")
async def startup():
    await database.connect()


@app.on_event("shutdown")
async def shutdown():
    await database.disconnect()


@app.get("/")
async def root():
    return {"message": "Welcome to FastAPI + Vue.js Boilerplate"}
