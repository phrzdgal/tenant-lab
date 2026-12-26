from fastapi import FastAPI
from typing import Literal

app = FastAPI()

@app.get("/health")
def say_status():
    return {"status": "ok"}

@app.get("/tenants/{tenant_id}")
def get_tenant_id(tenant_id: Literal["a", "b"]):
    return {"tenant_id": tenant_id}

