import requests
from tools import calculate, get_time

OLLAMA_URL = "http://localhost:11434/api/generate"


def ask_llm(prompt):

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": "llama3.2",
            "prompt": prompt,
            "stream": False
        }
    )

    return response.json()["response"]


def run_agent(query):

    # simple tool routing
    if "time" in query.lower():
        return get_time()

    if any(x in query for x in ["+", "-", "*", "/"]):
        return calculate(query)

    # otherwise ask LLM
    return ask_llm(query)


print("Agent3 ready. Type 'exit' to quit.")

while True:

    query = input("\nAsk something: ")

    if query.lower() in ["exit", "quit"]:
        break

    result = run_agent(query)

    print("\nAgent:", result)