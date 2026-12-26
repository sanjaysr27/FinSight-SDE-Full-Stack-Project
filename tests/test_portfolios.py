import pytest

@pytest.fixture
def sample_portfolio(client):
    response = client.post(
        "/portfolios",
        json={
            "name": "Sample Portfolio",
            "description": "Sample Description"
        }
    )

    assert response.status_code == 201

    return response.json()

def test_create_portfolio(client):
    payload = {
        "name": "Test Growth Portfolio",
        "description": "Automated testing portfolio"
    }

    response = client.post(
        "/portfolios",
        json=payload
    )

    assert response.status_code == 201

    data = response.json()

    assert isinstance(data["id"], int)
    assert data["name"] == payload["name"]
    assert data["description"] == payload["description"]

def test_get_portfolios(client, sample_portfolio):
    response = client.get("/portfolios")

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, list)
    assert len(data) == 1
    assert data[0] == sample_portfolio

def test_get_portfolio_by_id(client, sample_portfolio):
    portfolio_id = sample_portfolio["id"]

    response = client.get(f"/portfolios/{portfolio_id}")

    assert response.status_code == 200
    assert response.json() == sample_portfolio

def test_replace_portfolio(client, sample_portfolio):
    portfolio_id = sample_portfolio["id"]

    response = client.put(
        f"/portfolios/{portfolio_id}",
        json={"name": "Retirement Fund"}
    )

    assert response.status_code == 200

    data = response.json()

    assert data["name"] == "Retirement Fund"
    assert data["description"] is None
    assert data["id"] == portfolio_id

def test_patch_portfolio(client, sample_portfolio):
    portfolio_id = sample_portfolio["id"]

    response = client.patch(
        f"/portfolios/{portfolio_id}",
        json={"name": "Growth Fund"}
    )

    assert response.status_code == 200

    data = response.json()

    assert data["name"] == "Growth Fund"
    assert data["description"] == sample_portfolio["description"]
    assert data["id"] == portfolio_id

def test_delete_portfolio(client, sample_portfolio):
    portfolio_id = sample_portfolio["id"]

    response = client.delete(f"/portfolios/{portfolio_id}")

    assert response.status_code == 204
    assert response.content == b""

    get_response = client.get(f"/portfolios/{portfolio_id}")

    assert get_response.status_code == 404

@pytest.mark.parametrize(
    "payload",
    [
        {"name": ""},
        {"name": "     "},
        {"name": "A" * 101},
        {"name": "Test", "description": "A" * 501},
        {"name": "Test", "id": 100},
        {"name": None},
        {}
    ],
    ids=[
        "empty-name",
        "whitespace-name",
        "name-too-long",
        "description-too-long",
        "unexpected-field",
        "null-name",
        "missing-name"
    ]
)
def test_create_invalid_portfolio(client, payload):
    response = client.post("/portfolios", json=payload)

    assert response.status_code == 422

@pytest.mark.parametrize(
    "method",
    ["GET", "PUT", "PATCH", "DELETE"]
)
def test_nonexistent_portfolio(client, method):
    url = "/portfolios/999999"

    if method in ["PUT", "PATCH"]:
        response = client.request(
            method,
            url,
            json={"name": "Nonexistent Portfolio"}
        )
    else:
        response = client.request(method, url)

    assert response.status_code == 404
    assert response.json()["detail"] == "Portfolio not found"

@pytest.mark.parametrize(
    "payload, expected_status",
    [
        ({}, 400),
        ({"name": None}, 422),
        ({"description": None}, 422),
        ({"name": "     "}, 422),
        ({"id": 100}, 422)
    ],
    ids=[
        "empty-update",
        "null-name",
        "null-description",
        "whitespace-name",
        "unexpected-field"
    ]
)
def test_invalid_patch(
    client,
    sample_portfolio,
    payload,
    expected_status
):
    portfolio_id = sample_portfolio["id"]
    url = f"/portfolios/{portfolio_id}"

    response = client.patch(url, json=payload)

    assert response.status_code == expected_status

    get_response = client.get(url)

    assert get_response.status_code == 200
    assert get_response.json() == sample_portfolio

def test_put_missing_name(client, sample_portfolio):
    portfolio_id = sample_portfolio["id"]

    response = client.put(
        f"/portfolios/{portfolio_id}",
        json={"description": "Missing name"}
    )

    assert response.status_code == 422

def test_portfolio_name_trimming(client):
    response = client.post(
        "/portfolios",
        json={"name": "   Growth Portfolio   "}
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Growth Portfolio"