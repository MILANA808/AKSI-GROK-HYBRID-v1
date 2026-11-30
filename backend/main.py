from fastapi import FastAPI, WebSocket
from fastapi.middleware.cors import CORSMiddleware
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="AKSI × Grok Hybrid")

CORS_ORIGINS = [x.strip() for x in os.getenv("AKSI_CORS_ORIGINS", "http://localhost:3000,http://localhost:5173").split(",") if x.strip()]

app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"service": "AKSI × Grok Hybrid v1", "status": "prototype", "chat_enabled": False}

@app.get("/health")
def health():
    return {"status": "healthy", "service": "AKSI × Grok Hybrid v1", "chat_enabled": False}

# TODO: Add hybrid prompt, Globe API, Crypto signing, Chat endpoint
print("AKSI-GROK Hybrid prototype backend initialized; no chat model is connected")