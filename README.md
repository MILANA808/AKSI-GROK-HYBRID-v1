# AKSI-GROK-HYBRID-v1

This repository is an early FastAPI prototype for an AKSI/Grok integration.

**Current verified scope:** a health endpoint and a small CORS allowlist. There is no connected chat model, no 3D Globe implementation in this backend, and no crypto self-signing implementation here. The project does not demonstrate or prove machine consciousness.

Run the backend tests with:

```bash
python -m pip install -r backend/requirements.txt pytest httpx
PYTHONPATH=. pytest -q backend/test_security.py
```
