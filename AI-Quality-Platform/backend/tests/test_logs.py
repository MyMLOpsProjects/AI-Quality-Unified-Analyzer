from fastapi.testclient import TestClient
from app.main import app
import json

client = TestClient(app)


def test_collect_logs():

    response = client.post("/logs/collect")

    print("\n========== RESPONSE ==========")
    print("Status:", response.status_code)
    print("Headers:", response.headers)
    print("Body:", response.text)
    print("==============================")

    # This will always show the response in the failure message
    assert False, json.dumps(response.json(), indent=2)