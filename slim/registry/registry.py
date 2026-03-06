from slim.registry.storage import storage


class AgentRegistry:

    def register(self, agent_id, endpoint, capabilities):

        data = {
            "agent_id": agent_id,
            "endpoint": endpoint,
            "capabilities": capabilities,
            "status": "active"
        }

        storage.add(agent_id, data)

        return data

    def list_agents(self):

        return storage.list()


registry = AgentRegistry()