import requests


def dispatch(agent, message):

    endpoint = agent["endpoint"]

    response = requests.post(
        f"{endpoint}/task",
        json=message
    )

    return response.json()