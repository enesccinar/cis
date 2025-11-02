from fastapi.testclient import TestClient

from api.app.main import app

client = TestClient(app)


def test_healthz():
    r = client.get("/healthz")
    assert r.status_code == 200
    j = r.json()
    assert j["status"] == "ok"
    assert "version" in j


def test_rag_query_stub():
    payload = {"query": "What permit do I need for a deck?", "city": "Thousand Oaks", "top_k": 3}
    r = client.post("/v1/rag/query", json=payload)
    assert r.status_code == 200
    j = r.json()
    assert j["answer"].startswith("[STUB] Received query=")
    assert len(j["citations"]) == 1
