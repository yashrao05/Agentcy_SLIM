from fastapi import FastAPI
import requests

from agent.graph import app_graph
from slim.client.slim_client import send_task

app = FastAPI()

REGISTRY = "http://localhost:9000/register"


# Register agent on startup
@app.on_event("startup")
def register():

    data = {
        "agent_id": "agent1",
        "endpoint": "http://localhost:8001",
        "capabilities": [
            "text_polishing",
            "text_to_speech"
        ]
    }

    try:
        requests.post(REGISTRY, json=data)
        print("Agent1 registered")
    except Exception as e:
        print("Registry error:", e)


@app.post("/task")
def task(data: dict):

    query = data["content"]

    # If math expression → delegate to Agent3
    if any(op in query for op in ["+", "-", "*", "/"]):

        result = send_task(
            capability="math",
            content=query,
            sender="agent1"
        )

        return result

    # Otherwise use Agent1's LangGraph agent
    result = app_graph.invoke({
        "input": query,
        "thoughts": []
    })

    return {
        "agent": "agent1",
        "result": result["output"]
    }


@app.get("/health")
def health():

    return {"status": "running"}