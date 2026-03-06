import requests
from shared.config import REGISTRY_URL


def route(message):

    capability = message["metadata"]["capability"]

    response = requests.get(
        f"{REGISTRY_URL}/discover/{capability}"
    )

    return response.json()