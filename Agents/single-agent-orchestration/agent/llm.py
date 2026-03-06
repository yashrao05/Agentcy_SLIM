from langchain_ollama import ChatOllama

def get_llm(
    model: str = "llama3.2",
    temperature: float = 0.2,
    timeout: int = 120
):
    return ChatOllama(
        model=model,
        temperature=temperature,
        timeout=timeout
    )
