"""Minimal Gemini client (OpenAI-compatible endpoint, stdlib only). Optional: the product works without it."""
from __future__ import annotations
import json, os, time, threading, urllib.request, urllib.error

URL = os.environ.get("GEMINI_URL", "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions")
_lock = threading.Lock(); _last = [0.0]


def model() -> str:
    return os.environ.get("GEMINI_MODEL", "gemini-3.5-flash-lite")


def available() -> bool:
    return bool(os.environ.get("GEMINI_API_KEY"))


def chat(system: str, user: str, timeout: int = 60):
    """Returns (text, input_tokens, output_tokens). Throttled to GEMINI_RPM requests/min, retries on 429."""
    key = os.environ.get("GEMINI_API_KEY")
    if not key: raise RuntimeError("GEMINI_API_KEY is not set")
    rpm = int(os.environ.get("GEMINI_RPM", "12"))
    body = json.dumps({"model": model(), "temperature": 0, "messages": [
        {"role": "system", "content": system}, {"role": "user", "content": user}]}).encode()
    for _ in range(5):
        with _lock:
            w = _last[0] + 60.0 / rpm - time.time()
            if w > 0: time.sleep(w)
            _last[0] = time.time()
        req = urllib.request.Request(URL, body, {"Content-Type": "application/json", "Authorization": "Bearer " + key})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r: d = json.load(r)
            u = d.get("usage", {})
            return d["choices"][0]["message"]["content"].strip(), u.get("prompt_tokens", 0), u.get("completion_tokens", 0)
        except urllib.error.HTTPError as e:
            if e.code != 429: raise RuntimeError(f"model error {e.code}")
            time.sleep(15)
    raise RuntimeError("model is rate limited, try again in a minute")
