

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import pipelines

app = FastAPI(title="VectorShift Pipeline API")

# ── Middleware ────────────────────────────────────────────
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],          # allow all origins during development
    allow_credentials=False,      # must be False when allow_origins=["*"]
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Routers ───────────────────────────────────────────────
app.include_router(pipelines.router)


# ── Health check ──────────────────────────────────────────
@app.get("/")
def read_root():
    return {"Ping": "Pong"}
