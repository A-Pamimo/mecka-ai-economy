"""Minimal Gemini client for the preview (decision 0025). Logs every call; stops at the spending cap.

The session proxy substitutes the saved key for the placeholder bearer token.
"""
import datetime, hashlib, json, os, sys, time, urllib.request
sys.path.insert(0, "src")
from common import path

URL = "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions"
PRICE = {"gemini-3.5-flash-lite": (0.30, 2.50)}  # US dollars per million tokens, input and output
CAP_USD = 10.0
LOG = "logs/model_runs.jsonl"


def spent():
    if not os.path.exists(path(LOG)):
        return 0.0
    return sum(json.loads(l).get("cost_usd", 0.0) for l in open(path(LOG)) if l.strip())


def call(model, prompt, purpose, prompt_version):
    if spent() >= CAP_USD * 0.9:
        raise SystemExit(f"Spending cap reached: {spent():.2f} of {CAP_USD}")
    body = json.dumps({"model": model, "messages": [{"role": "user", "content": prompt}],
                       "response_format": {"type": "json_object"}}).encode()
    for attempt in range(5):
        try:
            req = urllib.request.Request(URL, data=body, headers={"Content-Type": "application/json", "Authorization": "Bearer proxy-injected"})
            j = json.loads(urllib.request.urlopen(req, timeout=180).read())
            break
        except Exception as e:  # transport errors only; an answer is never retried for its content
            err = str(e)
            time.sleep(30 * (attempt + 1))
    else:
        raise SystemExit("Gemini call failed: " + err)
    u = j.get("usage", {})
    pin, pout = PRICE[model]
    cost = u.get("prompt_tokens", 0) / 1e6 * pin + (u.get("total_tokens", 0) - u.get("prompt_tokens", 0)) / 1e6 * pout
    text = j["choices"][0]["message"]["content"]
    rec = {"time": datetime.datetime.now(datetime.UTC).strftime("%Y-%m-%dT%H:%M:%SZ"), "agent": "claude-code", "provider": "google",
           "model_requested": model, "model_returned": j.get("model"), "purpose": purpose, "prompt_version": prompt_version,
           "input_sha256": hashlib.sha256(prompt.encode()).hexdigest(), "output_sha256": hashlib.sha256(text.encode()).hexdigest(),
           "output": text, "prompt_tokens": u.get("prompt_tokens"), "total_tokens": u.get("total_tokens"), "cost_usd": round(cost, 6)}
    with open(path(LOG), "a") as f:
        f.write(json.dumps(rec) + "\n")
    return text
