import requests
from config import OLLAMA_URL, MODEL

def call_llm(prompt: str) -> str:
    res = requests.post(OLLAMA_URL, json={
        "model": MODEL,
        "prompt": prompt,
        "stream": False
    })
    text = res.json()["response"]
    return text.replace("```json", "").replace("```", "").strip()