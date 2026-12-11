"""Minimal OpenAI-compatible chat-completions client. No provider SDK required."""
from __future__ import annotations
import json, os, urllib.error, urllib.request

def complete(prompt: str, system: str = "You are a helpful assistant.", temperature: float = 0.2) -> str:
    api_key = os.getenv("AI_API_KEY")
    base = os.getenv("AI_API_BASE_URL", "https://api.openai.com/v1").rstrip("/")
    model = os.getenv("AI_MODEL", "gpt-4o-mini")
    if not api_key:
        raise RuntimeError("Set AI_API_KEY to enable the optional LLM feature.")
    payload = {"model": model, "temperature": temperature, "messages": [{"role": "system", "content": system}, {"role": "user", "content": prompt}]}
    request = urllib.request.Request(base + "/chat/completions", data=json.dumps(payload).encode(), headers={"Authorization": "Bearer " + api_key, "Content-Type": "application/json"}, method="POST")
    try:
        with urllib.request.urlopen(request, timeout=45) as response:
            data = json.loads(response.read().decode("utf-8"))
        return data["choices"][0]["message"]["content"]
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")[:500]
        raise RuntimeError(f"LLM API returned HTTP {exc.code}: {body}") from exc
    except (urllib.error.URLError, TimeoutError, KeyError, IndexError, json.JSONDecodeError) as exc:
        raise RuntimeError(f"LLM request failed: {exc}") from exc
