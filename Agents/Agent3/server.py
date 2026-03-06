from fastapi import FastAPI
from agent import run_agent
import requests

app = FastAPI()

REGISTRY = "http://localhost:9000/register"


@app.on_event("startup")
def register():

    data = {
        "agent_id": "agent3",
        "endpoint": "http://localhost:8002",
        "capabilities": ["math"]
    }

    requests.post(REGISTRY, json=data)


@app.post("/task")
def task(data: dict):

    result = run_agent(data["content"])

    return {
        "agent": "agent3",
        "result": result
    }