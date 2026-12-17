"""Local LLM (Ollama). Sirf explanation ke liye, faisla nahi karta."""
import requests


def explain(prompt, model="llama3.2"):
    response = requests.post("http://localhost:11434/api/generate", timeout=120,
                             json={"model": model, "prompt": prompt, "stream": False})
    response.raise_for_status()
    return response.json()["response"]
