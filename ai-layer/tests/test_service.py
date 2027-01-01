from fastapi.testclient import TestClient

from app.anomaly import find_anomalies
from app.main import app


def test_flags_reading_outside_range():
    assert find_anomalies([11.0, 11.5, 19.0], 10, 13)["outOfRange"] == [2]


def test_rejects_request_without_key():
    body = {"readings": [11], "minC": 10, "maxC": 13}
    assert TestClient(app).post("/anomalies", json=body).status_code == 401
