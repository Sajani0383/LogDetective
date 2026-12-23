import requests

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "qwen3:4b"


def generate_response(messages):
    """Send the conversation to Ollama and return the reply text, or None if it fails."""
    data = {
        "model": MODEL,
        "messages": messages,
        "stream": False,
    }

    try:
        response = requests.post(OLLAMA_URL, json=data, timeout=120)
        response.raise_for_status()
        result = response.json()
        return result["message"]["content"]

    except requests.exceptions.RequestException as error:
        print(f"[Error] Could not reach Ollama: {error}")
        return None