"""Minimal OpenAI-compatible chat example.

Set API_BASE_URL, API_KEY, and MODEL_ID_FROM_YOUR_CONSOLE for your provider.
For local Ollama, see the Ollama docs and use its current API format.
Do not commit API keys or send sensitive prompts to unreviewed services.
"""
import os
from openai import OpenAI

client = OpenAI(
    base_url=os.environ["API_BASE_URL"],
    api_key=os.environ["API_KEY"],
)

response = client.chat.completions.create(
    model=os.environ["MODEL_ID_FROM_YOUR_CONSOLE"],
    messages=[
        {"role": "user", "content": "Explain privacy-first AI in three sentences."}
    ],
)

print(response.choices[0].message.content)
