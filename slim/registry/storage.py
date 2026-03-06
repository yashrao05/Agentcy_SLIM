# slim/registry/storage.py

from typing import Dict, Any


class AgentStorage:

    def __init__(self):
        self.agents: Dict[str, Dict[str, Any]] = {}

    def add_agent(self, agent_id: str, data: Dict[str, Any]):
        self.agents[agent_id] = data

    def remove_agent(self, agent_id: str):
        if agent_id in self.agents:
            del self.agents[agent_id]

    def get_agent(self, agent_id: str):
        return self.agents.get(agent_id)

    def list_agents(self):
        return self.agents

    def update_agent(self, agent_id: str, data: Dict[str, Any]):
        if agent_id in self.agents:
            self.agents[agent_id].update(data)


# singleton storage instance
storage = AgentStorage()