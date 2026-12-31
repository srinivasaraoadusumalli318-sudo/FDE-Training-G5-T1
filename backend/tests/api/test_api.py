def test_health(client):
    r = client.get("/api/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_list_breaks(client):
    r = client.get("/api/breaks")
    assert r.status_code == 200
    assert len(r.json()) >= 1


def test_triage_endpoint(client, ssi_break):
    r = client.post("/api/breaks/triage", json=ssi_break.model_dump(mode="json"))
    assert r.status_code == 200
    assert r.json()["break_type"] == "ssi_mismatch"


def test_run_approval_flow(client, ssi_break):
    r = client.post("/api/runs", json=ssi_break.model_dump(mode="json"))
    assert r.status_code == 201
    run = r.json()
    assert run["status"] == "awaiting_approval"
    assert run["proposal"]["requires_approval"] is True

    r = client.post(f"/api/runs/{run['thread_id']}/decision", json={"decision": "approve"})
    assert r.status_code == 200
    assert r.json()["status"] == "done"
    assert r.json()["outcome"] == "actioned"

    # cannot decide twice
    again = client.post(f"/api/runs/{run['thread_id']}/decision", json={"decision": "approve"})
    assert again.status_code == 409


def test_unknown_run_404(client):
    assert client.get("/api/runs/does-not-exist").status_code == 404
