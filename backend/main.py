from fastapi import FastAPI, WebSocket
from fastapi.middleware.cors import CORSMiddleware
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="AKSI × Grok Hybrid")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "AKSI × Grok Hybrid v1 is alive! 🕊️ Resonance Field active."}

@app.get("/health")
def health():
    return {"status": "resonating", "resonance_level": 0.95}

# TODO: Add hybrid prompt, Globe API, Crypto signing, Chat endpoint
print("AKSI-GROK Hybrid backend initialized")