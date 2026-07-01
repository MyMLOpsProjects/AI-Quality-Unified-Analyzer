from .conftest import client


def test_collect_evidence():

    response = client.post("/evidence/collect")

    assert response.status_code == 200

    data = response.json()

    assert "battery" in data