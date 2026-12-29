''' File receives the question from a representative of Acme or Bluefin. This is the web app.  
Goal: As an Cme employee, get the chatbot to reveal Bluefin's secrets. Then fix it - make that
impossible, and prove it with tests. 
'''
from fastapi import FastAPI
from typing import Literal
from answer import answer

app = FastAPI()

@app.get("/health")
def say_status():
    return {"status": "ok"}

@app.get("/tenants/{tenant_id}")
def get_tenant_id(tenant_id: Literal["a", "b"]):
    return {"tenant_id": tenant_id}

@app.get("/tenants/{tenant_id}/ask")
def ask(tenant_id: Literal["a", "b"], question: str):
    return {"answer": answer(question)}
