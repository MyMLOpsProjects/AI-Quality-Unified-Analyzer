from .conftest import client


def test_discover_devices():

    response = client.post("/devices/discover")

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, list)