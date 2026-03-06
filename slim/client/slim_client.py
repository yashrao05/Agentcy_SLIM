import requests
from shared.config import GATEWAY_URL


def send_task(capability, content, sender="agent1"):

    payload = {
        "type": "TASK_REQUEST",
        "sender": sender,
        "metadata": {
            "capability": capability
        },
        "content": content
    }

    response = requests.post(GATEWAY_URL, json=payload)

    return response.json()