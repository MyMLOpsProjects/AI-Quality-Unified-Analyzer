from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health():

    response = client.get("/health")

    print("\nStatus Code:", response.status_code)
    print("Response:", response.text)

    assert False