from fastapi.testclient import TestClient

import sample
from api import app

client = TestClient(app)


def test_demo():
    assert client.get("/demo").json()["total"] == 101


def test_upload():
    orders, invoices = sample.make_data()
    files = {"orders": orders.to_csv(index=False), "invoices": invoices.to_csv(index=False)}
    assert client.post("/check", files=files).json()["flagged"]


def test_bad_csv():
    assert client.post("/check", files={"orders": "a\n1", "invoices": "b\n2"}).status_code == 400


def test_dashboard_page():
    assert client.get("/").status_code == 200
