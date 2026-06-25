import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


# =========================
# 🔥 1. CREATE transaction
# =========================
def test_create_transaction():
    response = client.post("/transactions/", json={
        "type": "income",
        "amount": 1000,
        "category": "salary",
        "date": "2025-01-01",
        "comment": "test income"
    })
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


# =========================
# 🔥 2. GET all transactions
# =========================
def test_get_transactions():
    response = client.get("/transactions/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


# =========================
# 🔥 3. GET stats
# =========================
def test_get_stats():
    response = client.get("/transactions/stats")
    assert response.status_code == 200
    data = response.json()
    assert "totalIncome" in data
    assert "totalExpense" in data
    assert "balance" in data


# =========================
# 🔥 4. GET by id (invalid route fix check)
# =========================
def test_get_transaction_by_id():
    # создаём запись
    create = client.post("/transactions/", json={
        "type": "expense",
        "amount": 100,
        "category": "food",
        "date": "2025-01-02",
        "comment": "lunch"
    })

    assert create.status_code == 200

    # берём список
    list_resp = client.get("/transactions/")
    tx_id = list_resp.json()[-1]["id"]

    # get by id
    response = client.get(f"/transactions/{tx_id}")
    assert response.status_code == 200


# =========================
# 🔥 5. PATCH full update
# =========================
def test_patch_transaction():
    list_resp = client.get("/transactions/")
    tx_id = list_resp.json()[0]["id"]

    response = client.patch(f"/transactions/{tx_id}", json={
        "type": "expense",
        "amount": 200,
        "category": "food",
        "date": "2025-01-03",
        "comment": "updated"
    })

    assert response.status_code == 200


# =========================
# 🔥 6. PATCH empty body
# =========================
def test_patch_empty():
    list_resp = client.get("/transactions/")
    tx_id = list_resp.json()[0]["id"]

    response = client.patch(f"/transactions/{tx_id}", json={})

    assert response.status_code == 200
    assert "message" in response.json()


# =========================
# 🔥 7. DELETE transaction
# =========================
def test_delete_transaction():
    create = client.post("/transactions/", json={
        "type": "income",
        "amount": 500,
        "category": "bonus",
        "date": "2025-01-04",
        "comment": "delete me"
    })

    list_resp = client.get("/transactions/")
    tx_id = list_resp.json()[-1]["id"]

    response = client.delete(f"/transactions/{tx_id}")
    assert response.status_code == 200


# =========================
# 🔥 8. DELETE not found
# =========================
def test_delete_not_found():
    response = client.delete("/transactions/999999")
    assert response.status_code in [404, 200]


# =========================
# 🔥 9. CREATE invalid amount
# =========================
def test_invalid_amount():
    response = client.post("/transactions/", json={
        "type": "income",
        "amount": -100,
        "category": "salary",
        "date": "2025-01-01",
        "comment": "bad"
    })
    assert response.status_code == 422


# =========================
# 🔥 10. CREATE missing fields
# =========================
def test_missing_fields():
    response = client.post("/transactions/", json={})
    assert response.status_code == 422


# =========================
# 🔥 11. FILTER by category
# =========================
def test_filter_category():
    response = client.get("/transactions/?category=food")
    assert response.status_code == 200


# =========================
# 🔥 12. EXPORT CSV
# =========================
def test_export():
    response = client.get("/transactions/export_to_csv")
    assert response.status_code == 200


# =========================
# 🔥 13. IMPORT CSV (empty file check)
# =========================
def test_import_empty_file():
    file = {"file": ("test.csv", "", "text/csv")}
    response = client.post("/transactions/import", files=file)
    assert response.status_code in [200, 422]


# =========================
# 🔥 14. FULL SCENARIO TEST
# =========================
def test_full_scenario():
    # create
    client.post("/transactions/", json={
        "type": "income",
        "amount": 1000,
        "category": "salary",
        "date": "2025-01-01",
        "comment": "scenario"
    })

    # list
    list_resp = client.get("/transactions/")
    assert list_resp.status_code == 200

    # stats
    stats = client.get("/transactions/stats")
    assert stats.status_code == 200

    # export
    export = client.get("/transactions/export_to_csv")
    assert export.status_code == 200