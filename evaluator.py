# evaluator.py
import requests
import json

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "gemma3"  # change to "mistral" if you pulled that instead

def query_model(prompt: str, model: str = MODEL) -> str:
    """Send a prompt to Ollama and return the response text."""
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0.0,   # deterministic — important for reproducibility
            "seed": 42
        }
    }
    try:
        response = requests.post(OLLAMA_URL, json=payload, timeout=120)
        response.raise_for_status()
        return response.json().get("response", "").strip()
    except requests.exceptions.ConnectionError:
        return "ERROR: Ollama not running. Run 'ollama serve' in a terminal."
    except Exception as e:
        return f"ERROR: {str(e)}"