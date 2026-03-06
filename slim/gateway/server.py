from fastapi import FastAPI
from slim.gateway.router import route
from slim.gateway.dispatcher import dispatch

app = FastAPI()


@app.post("/send")
def send(message: dict):

    agent = route(message)

    if not agent:

        return {"error": "No suitable agent found"}

    result = dispatch(agent, message)

    return result