"""Minimal Onshape REST client.

Keys: ~/.onshape_keys, access key on line 1, secret key on line 2 (chmod 600). Never print them.
Counted calls are logged to ./onshape_calls.log so the yearly allowance can be watched.
"""
import base64, json, os, re, time, urllib.error, urllib.request

BASE = "https://cad.onshape.com/api/v9"
LOG = os.environ.get("ONSHAPE_CALL_LOG", "onshape_calls.log")
REMAINING = {}   # endpoint -> X-Rate-Limit-Remaining, updated on every call
DRY_RUN = None   # set to a function(method, path, body) to run scripts offline


def _auth():
    path = os.path.expanduser(os.environ.get("ONSHAPE_KEYS", "~/.onshape_keys"))
    lines = [x.strip() for x in open(path) if x.strip()]
    if len(lines) != 2:
        raise RuntimeError(f"{path} must hold the access key and the secret key on two lines")
    return "Basic " + base64.b64encode(":".join(lines).encode()).decode()


def calls_used():
    return sum(1 for _ in open(LOG)) if os.path.exists(LOG) else 0


def _short(path):
    return re.sub(r"/[0-9a-f]{24}", "", path.split("?")[0])[:70]


def api(method, path, body=None, raw=False, timeout=75):
    """Call Onshape. Retries short rate limits and gateway errors; raises on long ones.

    A POST that times out may still have been applied: inspect before re-sending it.
    """
    if DRY_RUN:
        return DRY_RUN(method, path, body)
    data = json.dumps(body).encode() if body is not None else None
    for _ in range(4):
        head = {"Authorization": _auth(), "Accept": "*/*" if raw else "application/json;charset=UTF-8; qs=0.09"}
        if data is not None:
            head["Content-Type"] = "application/json;charset=UTF-8; qs=0.09"
        try:
            req = urllib.request.Request(BASE + path, data=data, method=method, headers=head)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                out = r.read()
                REMAINING[f"{method} {_short(path)}"] = r.headers.get("X-Rate-Limit-Remaining")
            with open(LOG, "a") as f:
                f.write(f"{method} {_short(path)}\n")
            return out if raw else (json.loads(out) if out else {})
        except urllib.error.HTTPError as e:
            if e.code == 429:
                wait = int(e.headers.get("Retry-After") or 10)
                if wait > 45:   # per-endpoint daily cap: waiting silently would hang for hours
                    raise RuntimeError(f"RATE LIMITED {method} {_short(path)} for {wait/3600:.1f} h")
                time.sleep(wait)
            elif e.code in (502, 503, 504):
                time.sleep(4)
            else:
                raise RuntimeError(f"HTTP {e.code} {method} {_short(path)}: {e.read().decode(errors='replace')[:500]}")
    raise RuntimeError(f"gave up on {method} {_short(path)}")


if __name__ == "__main__":   # connection test: one read-only call, prints no names or keys
    r = api("GET", "/documents?limit=1")
    print("connected; documents returned:", len(r.get("items", [])), "| calls logged:", calls_used())
