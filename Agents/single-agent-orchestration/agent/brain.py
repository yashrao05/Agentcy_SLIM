from agent.llm import get_llm
from agent.tools import calculator, system_info, current_time, Text_Polishing, Text_to_speech_conversion

def build_agent():
    llm = get_llm()
    tools = [calculator,system_info,current_time,Text_Polishing,Text_to_speech_conversion]
    llm_with_tools = llm.bind_tools(tools)
    return llm_with_tools
