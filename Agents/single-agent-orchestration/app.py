import streamlit as st
from agent.graph import app_graph

st.set_page_config(page_title="Real Autonomous Agent", layout="centered")

st.title("Agent")

query = st.text_input("Give the agent a task")

if st.button("Run Agent"):
    if not query:
        st.warning("Please enter a task")
    else:
        with st.spinner("Agent thinking..."):
            result = app_graph.invoke({
                "input": query,
                "thoughts": []
            })

        
        agent_response = result.get("output", "")

        st.success("Agent Response")
        st.write(agent_response)
