import pytest
from fastapi.testclient import TestClient

import main
from main import app

client = TestClient(app)


@pytest.fixture(autouse=True)
def reset_store() -> None:
    main.expenses_db.clear()
    main.next_id = 1


def test_create_expense_returns_201() -> None:
    payload = {
        "amount": 25.5,
        "currency": "USD",
        "category": "food",
        "note": "lunch",
    }
    response = client.post("/expenses", json=payload)

    assert response.status_code == 201
    data = response.json()
    assert data["id"] == 1
    assert data["amount"] == 25.5
    assert data["currency"] == "USD"
    assert data["category"] == "food"
    assert data["note"] == "lunch"
    assert response.headers.get("location") == "/expenses/1"


def test_get_expense_returns_200() -> None:
    created = client.post(
        "/expenses",
        json={"amount": 10.0, "currency": "USD", "category": "travel"},
    ).json()

    response = client.get(f"/expenses/{created['id']}")

    assert response.status_code == 200
    assert response.json()["id"] == created["id"]
    assert response.json()["category"] == "travel"


def test_get_missing_expense_returns_404() -> None:
    response = client.get("/expenses/999999")

    assert response.status_code == 404


def test_create_expense_bad_input_returns_422() -> None:
    response = client.post(
        "/expenses",
        json={"amount": -10, "currency": "USD", "category": "food"},
    )

    assert response.status_code == 422


def test_delete_expense_returns_204_and_then_404() -> None:
    created = client.post(
        "/expenses",
        json={"amount": 15.0, "currency": "USD", "category": "books"},
    ).json()
    expense_id = created["id"]

    delete_response = client.delete(f"/expenses/{expense_id}")
    assert delete_response.status_code == 204

    followup_response = client.get(f"/expenses/{expense_id}")
    assert followup_response.status_code == 404


def test_patch_explicit_null_returns_422() -> None:
    created = client.post(
        "/expenses",
        json={"amount": 15.0, "currency": "USD", "category": "books"},
    ).json()
    expense_id = created["id"]

    for field in ("amount", "currency", "category"):
        response = client.patch(f"/expenses/{expense_id}", json={field: None})
        assert response.status_code == 422


def test_create_expense_infinity_returns_422() -> None:
    response = client.post(
        "/expenses",
        json={"amount": "Infinity", "currency": "USD", "category": "food"},
    )

    assert response.status_code == 422


def test_create_expense_invalid_currency_returns_422() -> None:
    response = client.post(
        "/expenses",
        json={"amount": 10.0, "currency": "123", "category": "food"},
    )

    assert response.status_code == 422
