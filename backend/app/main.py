from fastapi import FastAPI

app = FastAPI(title="AgentVault")

@app.get("/health")
def health():
    return {"status": "ok"}
