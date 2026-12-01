"""One place for every pipeline model call: send, price, log (method 12; COORDINATION.md 8).

Each call appends one line to logs/model_runs.jsonl. Sampling settings are the provider defaults (config/models.yaml).
A run stops if a credential is missing, if the API returns a different model name from the one asked for, or if the
budget line it is charged to reaches its cap. The Anthropic key is read from the environment and never written out.
"""
import datetime, hashlib, json, os, re, threading, time, urllib.error, urllib.request
from common import path

LOG = "logs/model_runs.jsonl"
GOOGLE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions"
ANTHROPIC_URL = "https://api.anthropic.com/v1/messages"
_lock = threading.Lock()


class StopRun(Exception):
    pass


def config():
    """Read roles, prices and budgets from config/models.yaml without a YAML library (the file is flat enough)."""
    text = open(path("config/models.yaml"), encoding="utf8").read()
    roles = {m[0]: {"provider": m[1], "model": m[2]} for m in
             re.findall(r"^  (\w+):\s*\{provider: (\w+),\s*model: ([\w.\-]+)", text, re.M)}
    prices = {m[0]: (float(m[1]), float(m[2])) for m in
              re.findall(r"^  ([\w.\-]+):\s*\[([\d.]+), ([\d.]+)\]", text, re.M)}
    budgets = {m[0]: float(m[1]) for m in re.findall(r"^  (\w+):\s+(\d+)\s", text.split("\nbudgets:")[1], re.M)}
    return roles, prices, budgets


ROLES, PRICES, BUDGETS = config()


def spent(budget):
    if not os.path.exists(path(LOG)):
        return 0.0
    return sum(r.get("cost_usd", 0) for r in map(json.loads, open(path(LOG), encoding="utf8"))
               if r.get("budget") == budget)


def require_credentials():
    """Method 12: no run starts if a provider's credential is missing."""
    if not anthropic_key():
        raise StopRun("ANTHROPIC_API_KEY is not set in this session; no run starts (method 12).")


def anthropic_key():
    """The key, from ANTHROPIC_API_KEY or, if the session runtime withholds that name, PIPELINE_ANTHROPIC_KEY."""
    return os.environ.get("ANTHROPIC_API_KEY") or os.environ.get("PIPELINE_ANTHROPIC_KEY")


def _post(url, headers, body):
    req = urllib.request.Request(url, json.dumps(body).encode(), {"Content-Type": "application/json", **headers})
    for attempt in range(5):  # re-run only after a transport error, never because of the answer
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code not in (429, 500, 502, 503, 504, 529) or attempt == 4:
                raise StopRun(f"HTTP {e.code} from {url.split('/')[2]}: {e.read()[:300].decode(errors='replace')}")
        except (urllib.error.URLError, TimeoutError) as e:
            if attempt == 4:
                raise StopRun(f"transport error from {url.split('/')[2]}: {e}")
        time.sleep(2 ** attempt)


def call(role, prompt, prompt_version, budget, item_id="", max_tokens=300):
    """Send one prompt to the model behind a role. Returns (text, log record)."""
    provider, model = ROLES[role]["provider"], ROLES[role]["model"]
    with _lock:
        if spent(budget) >= BUDGETS[budget]:
            raise StopRun(f"budget {budget} has reached its cap of US${BUDGETS[budget]:.0f}")
    if provider == "google":
        out = _post(GOOGLE_URL, {"Authorization": "Bearer proxy-injected"},  # the session proxy puts the key in
                    {"model": model, "messages": [{"role": "user", "content": prompt}]})
        text = out["choices"][0]["message"]["content"] or ""
        tin = out["usage"]["prompt_tokens"]
        tout = out["usage"]["total_tokens"] - tin  # counts any thinking tokens as output
        returned = out["model"].replace("models/", "")
    else:
        out = _post(ANTHROPIC_URL, {"x-api-key": anthropic_key(), "anthropic-version": "2023-06-01"},
                    {"model": model, "max_tokens": max_tokens, "messages": [{"role": "user", "content": prompt}]})
        text = "".join(b.get("text", "") for b in out["content"] if b["type"] == "text")
        tin, tout, returned = out["usage"]["input_tokens"], out["usage"]["output_tokens"], out["model"]
    pin, pout = PRICES[model]
    rec = {"time": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"), "agent": "claude-code",
           "role": role, "provider": provider, "model_requested": model, "model_returned": returned,
           "prompt_version": prompt_version, "item_id": item_id,
           "input_sha256": hashlib.sha256(prompt.encode()).hexdigest(), "output": text,
           "tokens_in": tin, "tokens_out": tout, "cost_usd": round((tin * pin + tout * pout) / 1e6, 8),
           "budget": budget}
    with _lock:
        with open(path(LOG), "a", encoding="utf8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    if returned != model:
        raise StopRun(f"asked for {model}, API returned {returned}; stop until the evaluations are repeated")
    return text, rec
