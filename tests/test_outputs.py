import json
from pathlib import Path

REPORT = Path("/app/report.json")

EXPECTED = {
    "total_requests": 6,
    "unique_ips": 3,
    "top_path": "/index.html",
}


def load_report():
    with REPORT.open() as f:
        return json.load(f)


def test_report_exists():
    """Success Criterion 1: report.json is created."""
    assert REPORT.exists(), "report.json was not created"


def test_total_requests():
    """Success Criterion 2: total_requests is correct."""
    report = load_report()
    assert report["total_requests"] == EXPECTED["total_requests"]


def test_unique_ips():
    """Success Criterion 3: unique_ips is correct."""
    report = load_report()
    assert report["unique_ips"] == EXPECTED["unique_ips"]


def test_top_path():
    """Success Criterion 4: top_path is correct."""
    report = load_report()
    assert report["top_path"] == EXPECTED["top_path"]


def test_report_schema():
    """Success Criterion 5: report contains exactly the required fields."""
    report = load_report()
    assert set(report.keys()) == set(EXPECTED.keys())