from pathlib import Path

from analyzer import analyze_logs
from file_handler import read_logs
from log_parser import parse_log, parse_logs


def test_parse_log_normal():
     result = parse_log("2026-11-29 09:00:12 | 下载报表 | SUCCESS | 12")
     assert result == {
        "time": "2026-11-29 09:00:12",
        "task_name": "下载报表",
        "status": "SUCCESS",
        "duration": 12,
    }


def test_parse_log_bad_status():
     assert parse_log("2026-11-29 09:00:12 | 下载报表 | SUCCES | 12") is None



def test_parse_log_bad_duration():
     assert parse_log("2026-11-29 09:00:12 | 下载报表 | SUCCESS | abc") is None


def test_parse_log_missing_fields():
    assert parse_log("2026-11-29 09:00:12 | 下载报表") is None


def test_analyze_logs_basic():
    records = [
        {"time": "t1", "task_name": "a", "status": "SUCCESS", "duration": 10},
        {"time": "t2", "task_name": "b", "status": "SUCCESS", "duration": 20},
        {"time": "t3", "task_name": "c", "status": "FAILED", "duration": 30},
        {"time": "t4", "task_name": "d", "status": "SUCCESS", "duration": 40},
    ]
    summary = analyze_logs(records)
    assert summary["total"] == 4
    assert summary["success"] == 3
    assert summary["failed"] == 1
    assert summary["total_duration"] == 100
    assert summary["success_rate"] == 0.75


def test_analyze_logs_empty():
    summary = analyze_logs([])
    assert summary["total"] == 0
    assert summary["success_rate"] == 0


def test_full_pipeline_with_real_file():
    log_file = Path(__file__).resolve().parent / "logs.txt"
    summary = analyze_logs(parse_logs(read_logs(log_file)))
    assert summary["total"] == 8
    assert summary["success"] == 5
    assert summary["failed"] == 3
    assert summary["total_duration"] == 113
    assert summary["success_rate"] == 0.625