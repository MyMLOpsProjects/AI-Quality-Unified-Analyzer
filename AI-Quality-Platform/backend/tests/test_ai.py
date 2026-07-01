from .conftest import client


def test_ai_analysis():

    response = client.post("/ai/analyze")

    assert response.status_code == 200

    data = response.json()

    assert data["success"] is True

    assert "analysis" in data