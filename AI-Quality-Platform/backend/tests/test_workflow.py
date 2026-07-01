from .conftest import client


def test_complete_workflow():

    response = client.post("/workflow/run")

    assert response.status_code == 200

    data = response.json()

    assert data["success"] is True

    assert "investigation" in data