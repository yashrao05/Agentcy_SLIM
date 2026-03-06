from fastapi import FastAPI
from slim.registry.registry import registry
from slim.registry.discovery import discovery

app = FastAPI()


@app.post("/register")
def register(data: dict):

    return registry.register(
        data["agent_id"],
        data["endpoint"],
        data["capabilities"]
    )


@app.get("/agents")
def agents():

    return registry.list_agents()


@app.get("/discover/{capability}")
def discover(capability: str):

    return discovery.find(capability)