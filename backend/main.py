# from fastapi import FastAPI
# from contextlib import asynccontextmanager
# from app.api import tasks, auth

# @asynccontextmanager
# async def lifespan(app: FastAPI):
#     # Startup logic
#     print("FastAPI application starting up...")
#     yield
#     # Shutdown logic
#     print("FastAPI application shutting down.")

# app = FastAPI(lifespan=lifespan)

# app.include_router(tasks.router, prefix="/api/v1", tags=["tasks"])
# app.include_router(auth.router, prefix="/api/v1", tags=["auth"])

# @app.get("/")
# def read_root():
#     return {"message": "Welcome to the FastAPI backend!"}

# =========================================================
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from app.api import tasks, auth, chat
from app.db import create_db_and_tables

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup logic
    print("FastAPI application starting up...")
    create_db_and_tables()
    await chat.agent.initialize()
    yield
    # Shutdown logic
    print("FastAPI application shutting down.")
    await chat.agent.shutdown()

app = FastAPI(title="Todo App Phase 2", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
    "http://localhost:3000",
    "http://127.0.0.1:3000",
    "http://localhost:3001",
    "http://127.0.0.1:3001"
],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(tasks.router, prefix="/api/v1/tasks", tags=["tasks"])
app.include_router(auth.router, prefix="/api/v1/auth", tags=["auth"])
app.include_router(chat.router, prefix="/chat", tags=["chat"])

@app.get("/")
def read_root():
    return {"status": "Backend is running"}
