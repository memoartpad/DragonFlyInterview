from __future__ import annotations

from fastapi import FastAPI
from contextlib import asynccontextmanager
from fastapi.middleware.cors import CORSMiddleware
from api.task import router
from db.models import Base
from db.session import engine

@asynccontextmanager
async def lifespan(app: FastAPI):
    # ---- Startup ----
    print("Creating database tables if not exist...")
    Base.metadata.create_all(bind=engine)

    yield  # app runs here

    # ---- Shutdown ----
    print("Shutting down...")

app = FastAPI(title="Task app", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)
