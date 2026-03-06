from typing import TypedDict, List

class AgentState(TypedDict):
    input: str
    thoughts: List[str]
    output: str
