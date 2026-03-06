from slim.registry.registry import registry


class Discovery:

    def find(self, capability):

        agents = registry.list_agents()

        for agent in agents.values():

            if capability in agent["capabilities"]:
                return agent

        return None


discovery = Discovery()