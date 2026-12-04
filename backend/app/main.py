from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.database import connection, initialise_database

@asynccontextmanager
async def lifespan(app: FastAPI):
    initialise_database()
    yield

app = FastAPI(title="AgentVault", lifespan=lifespan)

@app.get("/health")
def health():
    with connection() as db:
        db.execute("SELECT 1").fetchone()
    return {"status": "ok"}
