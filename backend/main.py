"""
Personal knowledge graph visualizer
"""

from fastapi import FastAPI
import import json
import io
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import json

app = FastAPI(title="knowledge-graph", description="Personal knowledge graph visualizer")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
async def health():
    return {"status": "ok", "project": "knowledge-graph"}


@app.get("/api/info")
async def info():
    return {"name": "knowledge-graph", "description": "Personal knowledge graph visualizer"}
