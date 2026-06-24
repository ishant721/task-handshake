import json
from pathlib import Path


def test_report_exists_and_valid_json():
    """1. The output file `/app/report.json` exists and is a valid JSON file."""
    path = Path("/app/report.json")
    assert path.exists(), "no report.json found"
    try:
        with open(path) as f:
            json.load(f)
    except json.JSONDecodeError:
        assert False, "report.json is not valid JSON"


def test_total_requests():
    """2. The report contains a `"total_requests"` key with the correct integer count of requests in the log file."""
    path = Path("/app/report.json")
    with open(path) as f:
        data = json.load(f)
    assert "total_requests" in data, "total_requests key is missing"
    assert data["total_requests"] == 6, f"Expected 6 total requests, got {data['total_requests']}"


def test_unique_ips():
    """3. The report contains a `"unique_ips"` key with the correct integer count of unique client IP addresses in the log file."""
    path = Path("/app/report.json")
    with open(path) as f:
        data = json.load(f)
    assert "unique_ips" in data, "unique_ips key is missing"
    assert data["unique_ips"] == 3, f"Expected 3 unique IPs, got {data['unique_ips']}"


def test_top_path():
    """4. The report contains a `"top_path"` key with the string value of the most frequently requested path."""
    path = Path("/app/report.json")
    with open(path) as f:
        data = json.load(f)
    assert "top_path" in data, "top_path key is missing"
    assert data["top_path"] == "/index.html", f"Expected top_path to be '/index.html', got '{data['top_path']}'"
