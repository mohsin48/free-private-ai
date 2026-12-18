"""Send a chat request to the local Free Private AI server."""
import requests

BASE_URL = "http://127.0.0.1:8080/v1"
MODEL = "qwen2.5:3b"  # Replace with a model shown in the UI.

response = requests.post(
    f"{BASE_URL}/chat/completions",
    json={
        "model": MODEL,
        "messages": [{"role": "user", "content": "Explain local AI in 3 sentences."}],
        "stream": False,
    },
    timeout=300,
)
response.raise_for_status()
print(response.json()["choices"][0]["message"]["content"])
