
from fastapi.testclient import TestClient
from api import app

client = TestClient(app)

def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_get_all_audits():
    response = client.get("/audit")
    assert response.status_code == 200
    data = response.json()
    assert data["total_conversations"] == 6
    assert len(data["results"]) == 6

def test_get_single_audit():
    response = client.get("/audit/CALL-006")
    assert response.status_code == 200
    data = response.json()
    assert data["audit_status"] == "FLAGGED"
    assert any(v["invariant_id"] == "INV-05" for v in data["violations"])

def test_unknown_conversation():
    response = client.get("/audit/UNKNOWN")
    assert response.status_code == 404

