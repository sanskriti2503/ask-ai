import json
import os

MEMORY_FILE = ".ai_session.json"

def load_memory():
    """Loads the conversation history from the local JSON file."""
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "r") as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return []
    return []

def save_memory(history):
    """Saves the conversation history to the local JSON file."""
    with open(MEMORY_FILE, "w") as f:
        json.dump(history, f, indent=4)

def clear_memory():
    """Clears the session history."""
    if os.path.exists(MEMORY_FILE):
        os.remove(MEMORY_FILE)