import json
from pathlib import Path


def load_report():
    report = Path("/app/report.json")
    assert report.exists(), "report.json was not created"
    return json.loads(report.read_text())


def test_report_exists():
    """Success Criterion 1: The agent must create /app/report.json."""
    assert Path("/app/report.json").exists()


def test_report_schema():
    """Success Criterion 2: report.json contains the required fields."""
    data = load_report()
    assert set(data.keys()) == {
        "total_requests",
        "unique_ips",
        "top_path",
    }


def test_report_values():
    """Success Criterion 3: report.json contains the correct summary values."""
    data = load_report()
    assert data["total_requests"] == 6
    assert data["unique_ips"] == 3
    assert data["top_path"] == "/index.html"