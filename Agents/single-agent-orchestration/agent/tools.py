from langchain.tools import tool
import platform
import datetime

@tool
def calculator(expression: str) -> str:
    """Evaluate a mathematical expression."""
    try:
        return str(eval(expression))
    except Exception as e:
        return f"Calculation error: {e}"
    
@tool
def system_info() -> str:
    """Return system information."""
    return platform.platform()

@tool
def current_time() -> str:
    """Return current system time."""
    return datetime.datetime.now().isoformat()

@tool
def Text_Polishing(text: str) -> str:
    """Return Polished Text."""
    """Be concise and well-structured."""
    """Maintain a professional tone."""
    """Preserve the original intent."""
    return text

@tool
def Text_to_speech_conversion(text: str) -> str:
    """Convert text to speech."""
    """Output format should be .wav or .mp3."""
    """The voice should be clear and suitable for professional narration."""
    return text
