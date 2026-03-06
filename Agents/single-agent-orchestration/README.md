# Single Agent 

This project implements a **production-structured single autonomous AI agent** using **LangGraph** and **LangChain**, powered by a **local Ollama LLM** and presented through a **Streamlit web interface**.  
The agent can reason, invoke tools, perform multi-step execution, and generate **spoken audio output** using Text-to-Speech.

---

#  Features

- Autonomous reasoning using LangGraph
- Multi-tool execution (calculator, system info, time, text polishing)
- Offline LLM inference using Ollama
- Text-to-Speech output generation
- Clean production-level project structure
- Streamlit-based interactive UI



#  Tools, Libraries, and Models Used

### 🔹 Programming Language
- **Python 3.10+**

### 🔹 Core Frameworks
- **LangChain (v1.x)**  
  Used for LLM abstraction, tool definition, and message handling.
- **LangGraph**  
  Used for agent orchestration, looping, and tool-execution control flow.

### 🔹 Language Model
- **Ollama**
  - Runs a **local LLM** (e.g., `llama3.1`)
  - No internet or external API required

### 🔹 Frontend
- **Streamlit**
  - Provides a simple web UI for user input and output
  - Plays generated audio responses

### 🔹 Tools Implemented
- **Calculator Tool** – evaluates mathematical expressions
- **System Info Tool** – retrieves OS/system information
- **Current Time Tool** – returns live system time
- **Text Polishing Tool** – rewrites text in a professional tone

### 🔹 Text-to-Speech
- **pyttsx3 (offline TTS)**
  - Converts final agent responses into `.wav` audio
  - Audio files are stored in `outputs/audio/`

---

## ▶️ How to Run the Streamlit App

### 1️⃣ Prerequisites

- Python installed (`python --version`)
- Ollama installed and running
- A model pulled in Ollama (example):
  ```bash
  ollama pull llama3.1
"# MultiTool_Single_Agent" 
