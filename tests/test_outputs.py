import json
import pytest
from pathlib import Path
from collections import Counter

REPORT_PATH = "/app/report.json"
LOG_PATH = "/app/access.log"

def test_report_exists():
    """Criterion 1: Report must exist at /app/report.json"""
    assert Path(REPORT_PATH).exists(), "Report file not found at /app/report.json"

def test_report_is_valid_json():
    """Report must be valid JSON"""
    with open(REPORT_PATH) as f:
        data = json.load(f)
    assert isinstance(data, dict), "Report must be a JSON object"

def test_total_requests_matches_log():
    """Criterion 1: total_requests must equal number of log entries"""
    with open(REPORT_PATH) as f:
        data = json.load(f)
    
    with open(LOG_PATH) as f:
        line_count = sum(1 for _ in f if _.strip())
    
    assert data.get("total_requests") == line_count, f"Expected {line_count}, got {data.get('total_requests')}"

def test_unique_ips_count():
    """Criterion 2: unique_ips must count distinct IP addresses"""
    with open(REPORT_PATH) as f:
        data = json.load(f)
    
    ips = set()
    with open(LOG_PATH) as f:
        for line in f:
            if line.strip():
                ip = line.split()[0]
                ips.add(ip)
    
    assert data.get("unique_ips") == len(ips), f"Expected {len(ips)}, got {data.get('unique_ips')}"

def test_top_path_correct():
    """Criterion 3: top_path must be most frequent path"""
    with open(REPORT_PATH) as f:
        data = json.load(f)
    
    paths = []
    with open(LOG_PATH) as f:
        for line in f:
            if line.strip():
                parts = line.split()
                if len(parts) >= 7:
                    path = parts[6]
                    paths.append(path)
    
    if paths:
        top = Counter(paths).most_common(1)[0][0]
        assert data.get("top_path") == top, f"Expected '{top}', got '{data.get('top_path')}'"
    else:
        assert data.get("top_path") == "", "Expected empty string for top_path when log is empty"

def test_status_counts_correct():
    """Criterion 4: status_counts must correctly count status codes"""
    with open(REPORT_PATH) as f:
        data = json.load(f)
    
    statuses = Counter()
    with open(LOG_PATH) as f:
        for line in f:
            if line.strip():
                parts = line.split()
                if len(parts) >= 8:
                    status = parts[7]
                    statuses[status] += 1
    
    for status, count in statuses.items():
        assert data.get("status_counts", {}).get(status, 0) == count, f"Status {status} count mismatch"

def test_bytes_sent_total():
    """Criterion 5: bytes_sent must sum all response sizes"""
    with open(REPORT_PATH) as f:
        data = json.load(f)
    
    total_bytes = 0
    with open(LOG_PATH) as f:
        for line in f:
            if line.strip():
                parts = line.split()
                if len(parts) >= 9:
                    try:
                        total_bytes += int(parts[8])
                    except ValueError:
                        pass
    
    assert data.get("bytes_sent") == total_bytes, f"Expected {total_bytes}, got {data.get('bytes_sent')}"

def test_all_required_fields_present():
    """All required fields must be present"""
    required = ["total_requests", "unique_ips", "top_path", "status_counts", "bytes_sent"]
    with open(REPORT_PATH) as f:
        data = json.load(f)
    
    for field in required:
        assert field in data, f"Missing required field: {field}"

