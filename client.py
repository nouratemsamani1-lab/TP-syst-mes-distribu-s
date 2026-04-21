import json
import uuid
from urllib.request import Request, urlopen
from urllib.error import HTTPError

BASE = "http://127.0.0.1:8080"
TOKEN = "secret-token-abc123"


def api_request(method, url, data=None, token=None):

    # préparer body
    body = None
    if data:
        body = json.dumps(data).encode()

    # créer requête
    req = Request(url, data=body, method=method)
    req.add_header("Content-Type", "application/json")

    # ajouter ID unique
    request_id = str(uuid.uuid4())
    req.add_header("X-Request-Id", request_id)

    # ajouter token
    if token:
        req.add_header("Authorization", f"Bearer {token}")

    try:
        with urlopen(req) as resp:
            result = json.loads(resp.read().decode())
            print("✅", resp.status, result)

    except HTTPError as e:
        print("❌ HTTP ERROR:", e.code)


# TESTS

print("---- TEST HEALTH ----")
api_request("GET", f"{BASE}/health")

print("---- CREATE DOC ----")
api_request(
    "POST",
    f"{BASE}/documents",
    data={"title": "Doc1", "content": "Hello"},
    token=TOKEN
)

print("---- TEST SANS TOKEN ----")
api_request(
    "POST",
    f"{BASE}/documents",
    data={"title": "Hack", "content": "Test"}
)