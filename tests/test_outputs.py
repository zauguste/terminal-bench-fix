import json
from pathlib import Path


def test_total_requests():
    """1. It contains a `total_requests` key with an integer value representing the total number of requests in the access log."""
    report_file = Path("/app/report.json")
    assert report_file.exists(), "no report.json found"
    
    with open(report_file) as f:
        data = json.load(f)
    
    assert "total_requests" in data, "total_requests key missing"
    assert data["total_requests"] == 6, f"Expected 6 total requests, got {data['total_requests']}"


def test_unique_ips():
    """2. It contains a `unique_ips` key with an integer value representing the number of unique IP addresses (clients) in the log."""
    report_file = Path("/app/report.json")
    assert report_file.exists(), "no report.json found"
    
    with open(report_file) as f:
        data = json.load(f)
    
    assert "unique_ips" in data, "unique_ips key missing"
    assert data["unique_ips"] == 3, f"Expected 3 unique IPs, got {data['unique_ips']}"


def test_top_path():
    """3. It contains a `top_path` key with a string value representing the most popular path requested."""
    report_file = Path("/app/report.json")
    assert report_file.exists(), "no report.json found"
    
    with open(report_file) as f:
        data = json.load(f)
    
    assert "top_path" in data, "top_path key missing"
    assert data["top_path"] == "/index.html", f"Expected '/index.html' as top path, got {data['top_path']}"
