import json
import time
import random
from urllib.request import Request, urlopen


def request_api():
    url = "http://localhost:8080/documents"

    data = json.dumps({
        "title": "Test",
        "content": "Hello"
    }).encode()

    req = Request(url, data=data, method="POST")
    req.add_header("Content-Type", "application/json")
    req.add_header("Authorization", "Bearer 123456")

    try:
        with urlopen(req, timeout=5) as res:
            print(res.read().decode())
            return True
    except:
        return False


def retry():
    for i in range(3):
        if request_api():
            return
        delay = random.uniform(0, 2 ** i)
        print(f"Retry in {delay:.2f}s")
        time.sleep(delay)


retry()