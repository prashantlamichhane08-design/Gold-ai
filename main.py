import json
import os
import sqlite3
import uuid
from datetime import datetime, timezone
from pathlib import Path

from fastapi import FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = os.getenv("DATABASE_PATH", str(BASE_DIR / "goldai.db"))
APP_API_TOKEN = os.getenv("APP_API_TOKEN", "")

app = FastAPI(title="Gold.ai API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://prashantlamichhane08-design.github.io",
        "http://localhost:5500",
        "http://127.0.0.1:5500",
    ],
    allow_credentials=False,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["Content-Type", "Authorization"],
)

def connect_db():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection

def initialize_database():
    with connect_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS jobs (
                id TEXT PRIMARY KEY,
                kind TEXT NOT NULL,
                prompt TEXT NOT NULL,
                settings TEXT NOT NULL,
                status TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)
        conn.commit()

initialize_database()

class JobRequest(BaseModel):
    kind: str = Field(pattern="^(image|video)$")
    prompt: str = Field(min_length=3, max_length=10000)
    settings: dict = Field(default_factory=dict)

def verify_token(authorization: str | None):
    if APP_API_TOKEN and authorization != f"Bearer {APP_API_TOKEN}":
        raise HTTPException(status_code=401, detail="Invalid or missing API token")

@app.get("/")
def root():
    return {"service": "Gold.ai API", "status": "online", "preview_mode": True}

@app.get("/health")
def health():
    return {"ok": True, "service": "gold-ai-api", "preview_mode": True}

@app.post("/api/jobs")
def create_job(payload: JobRequest, authorization: str | None = Header(default=None)):
    verify_token(authorization)
    job_id = str(uuid.uuid4())
    created_at = datetime.now(timezone.utc).isoformat()
    # Preview-only: no image/video provider is called and no credits are spent.
    with connect_db() as conn:
        conn.execute(
            "INSERT INTO jobs (id, kind, prompt, settings, status, created_at) VALUES (?, ?, ?, ?, ?, ?)",
            (job_id, payload.kind, payload.prompt, json.dumps(payload.settings), "preview_saved", created_at),
        )
        conn.commit()
    return {
        "job_id": job_id,
        "kind": payload.kind,
        "status": "preview_saved",
        "preview_mode": True,
        "message": "Request saved. No AI provider was called and no credits were used.",
        "created_at": created_at,
    }

@app.get("/api/jobs/{job_id}")
def get_job(job_id: str, authorization: str | None = Header(default=None)):
    verify_token(authorization)
    with connect_db() as conn:
        row = conn.execute(
            "SELECT id, kind, status, created_at FROM jobs WHERE id = ?", (job_id,)
        ).fetchone()
    if row is None:
        raise HTTPException(status_code=404, detail="Job not found")
    return dict(row)

@app.get("/api/jobs")
def list_jobs(authorization: str | None = Header(default=None), limit: int = 20):
    verify_token(authorization)
    limit = max(1, min(limit, 100))
    with connect_db() as conn:
        rows = conn.execute(
            "SELECT id, kind, status, created_at FROM jobs ORDER BY created_at DESC LIMIT ?",
            (limit,),
        ).fetchall()
    return {"jobs": [dict(row) for row in rows]}
