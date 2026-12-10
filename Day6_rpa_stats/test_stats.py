from stats import (
    avg_duration_by_status,
    count_by_status,
    failed_task_names,
    slowest_tasks,
)

RECORDS = [
    {"time": "t1", "task_name": "a", "status": "SUCCESS", "duration": 10},
    {"time": "t2", "task_name": "b", "status": "FAILED", "duration": 30},
    {"time": "t3", "task_name": "c", "status": "SUCCESS", "duration": 20},
    {"time": "t4", "task_name": "d", "status": "FAILED", "duration": 50},
]


def test_count_by_status():
    assert count_by_status(RECORDS) == {"SUCCESS": 2, "FAILED": 2}


def test_avg_duration_by_status():
    assert avg_duration_by_status(RECORDS) == {"SUCCESS": 15.0, "FAILED": 40.0}


def test_failed_task_names():
    assert failed_task_names(RECORDS) == ["b", "d"]


def test_slowest_tasks_top2():
    result = slowest_tasks(RECORDS, 2)
    assert result == [
        {"task_name": "d", "duration": 50},
        {"task_name": "b", "duration": 30},
    ]


def test_empty_records():
    assert count_by_status([]) == {}
    assert failed_task_names([]) == []