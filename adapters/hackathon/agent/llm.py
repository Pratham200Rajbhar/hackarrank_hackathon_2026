"""Optional Gemini polish for the free-text `rationale` column only.

Enable with LLM_POLISH=1. Uses Gemini's OpenAI-compatible endpoint (stdlib urllib, no SDK).
Key: GEMINI_API_KEY (or a proxy that injects the Authorization header). Model: GEMINI_MODEL
(default gemini-3.5-flash-lite). Temperature 0, results cached on disk.

Safety: the deterministic rationale stays the source of truth. The model's rewrite is accepted
only if every number and every id (ad_/scope_/case_/rep_ ...) of the original appears in it and it
introduces no new number or id. Otherwise the deterministic text is kept.
"""
import hashlib, json, os, re, time, threading, urllib.request, urllib.error, concurrent.futures as cf

URL = "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions"
MODEL = os.environ.get("GEMINI_MODEL", "gemini-3.5-flash-lite")
CACHE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "traces", "llm_cache.json")
SYS = ("You edit a marketing-budget decision note. Rewrite it so a busy marketing manager can read it quickly: "
       "plain sentences, no jargon, same order of facts. Keep EVERY number, dollar amount, percentage, date and "
       "identifier (like ad_12, scope_3) exactly as written. Do not add facts, numbers or recommendations. "
       "Return only the rewritten text.")
TOK = re.compile(r"[A-Za-z]+_\d+|\d+(?:\.\d+)?")


def _key():
    return os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY") or "proxy-injected"


_lock = threading.Lock(); _last = [0.0]
RPM = int(os.environ.get("GEMINI_RPM", "12"))  # free tier is 15/min


def _call(text, system=None):
    for attempt in range(6):
        with _lock:  # global throttle
            w = _last[0] + 60.0 / RPM - time.time()
            if w > 0: time.sleep(w)
            _last[0] = time.time()
        try:
            return _raw(text, system)
        except urllib.error.HTTPError as e:
            if e.code != 429: raise
            time.sleep(20)
    raise RuntimeError("rate limited")


def _raw(text, system=None):
    body = json.dumps({"model": MODEL, "temperature": 0, "messages": [
        {"role": "system", "content": system or SYS}, {"role": "user", "content": text}]}).encode()
    req = urllib.request.Request(URL, body, {"Content-Type": "application/json", "Authorization": "Bearer " + _key()})
    with urllib.request.urlopen(req, timeout=60) as r:
        d = json.load(r)
    u = d.get("usage", {})
    return d["choices"][0]["message"]["content"].strip(), u.get("prompt_tokens", 0), u.get("completion_tokens", 0)


def preserved(orig, new):
    """True if the rewrite keeps exactly the same set of numbers/ids as the original."""
    a, b = set(TOK.findall(orig)), set(TOK.findall(new))
    return a == b and len(new) > 20


def polish_all(rows, usage):
    cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
    stats = {"ok": 0, "fallback": 0, "error": 0}

    def one(row):
        t = row["rationale"]; k = hashlib.sha256((MODEL + t).encode()).hexdigest()
        if k in cache:
            return row, cache[k], None
        for _ in range(3):
            try:
                out, i, o = _call(t)
                return row, out, (k, i, o)
            except Exception:
                pass
        return row, None, None

    with cf.ThreadPoolExecutor(4) as ex:
        for row, out, meta in ex.map(one, rows):
            if meta:
                cache[meta[0]] = out; usage.record("google", MODEL, meta[1], meta[2])
            if out is None: stats["error"] += 1
            elif preserved(row["rationale"], out): row["rationale"] = out; stats["ok"] += 1
            else: stats["fallback"] += 1
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    json.dump(cache, open(CACHE, "w"))
    return stats


def _call_json(system, text):
    return _call(text, system)
