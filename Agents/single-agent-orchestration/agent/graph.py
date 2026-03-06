from langgraph.graph import StateGraph, END
from langchain_core.messages import HumanMessage, AIMessage, ToolMessage
from agent.state import AgentState
from agent.brain import build_agent
from agent.tools import calculator, system_info, current_time, Text_Polishing, Text_to_speech_conversion

agent = build_agent()


TOOLS = {
    "calculator": calculator,
    "system_info": system_info,
    "current_time": current_time,
    "Text_Polishing": Text_Polishing,
    "Text_to_speech_conversion": Text_to_speech_conversion

}

def agent_node(state: AgentState):
    messages = [HumanMessage(content=state["input"])]

    while True:
        response = agent.invoke(messages)

        # Always keep the response for context
        messages.append(response)

       
        if isinstance(response, AIMessage) and not response.tool_calls:
            return {
                "output": response.content or "",
                "thoughts": state.get("thoughts", []) + ["Agent finished"]
            }

       
        if isinstance(response, AIMessage) and response.tool_calls:
            for tool_call in response.tool_calls:
                tool_name = tool_call["name"]
                tool_args = tool_call["args"]

                tool_result = TOOLS[tool_name].invoke(tool_args)

                messages.append(
                    ToolMessage(
                        tool_call_id=tool_call["id"],
                        content=str(tool_result)
                    )
                )


       
        final_response = agent.invoke(messages)
        output = final_response.content or ""

    else:
      
        output = response.content or ""

    return {
        "output": output,
        "thoughts": state.get("thoughts", []) + ["Agent completed tool execution"]
    }


def build_graph():
    graph = StateGraph(AgentState)
    graph.add_node("agent", agent_node)
    graph.set_entry_point("agent")
    graph.add_edge("agent", END)
    return graph.compile()


app_graph = build_graph()
