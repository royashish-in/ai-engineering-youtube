"""Local-First Python AI Stack via Ollama's OpenAI-Compatible Endpoint.

Short: https://youtube.com/shorts/Yydu7QtxLlU

Prerequisites:
  1. Install Ollama: https://ollama.com
  2. Pull a local model: ollama pull qwen3:14b
  3. Install SDK: pip install openai
"""
from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama",
)

if __name__ == "__main__":
    msgs = [{"role": "user", "content": "Explain prompt caching in one sentence."}]
    res = client.chat.completions.create(
        model="qwen3:14b",
        messages=msgs,
    )
    print(res.choices[0].message.content)
