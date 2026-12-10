from pathlib import Path

from analyzer import analyze_logs
from file_handler import read_logs
from log_parser import parse_logs

# 测试 1:4 条记录,3 成功 1 失败
records = [
    {"time": "t1", "task_name": "a", "status": "SUCCESS", "duration": 10},
    {"time": "t2", "task_name": "b", "status": "SUCCESS", "duration": 20},
    {"time": "t3", "task_name": "c", "status": "FAILED", "duration": 30},
    {"time": "t4", "task_name": "d", "status": "SUCCESS", "duration": 40},
]

summary = analyze_logs(records)
assert summary["total"] == 4,"测试1失败:总数"
assert summary["success"] == 3, "测试1失败:成功数"
assert summary["failed"] == 1, "测试1失败:失败数"
assert summary["total_duration"] == 100, "测试1失败:总耗时"
assert summary["success_rate"] == 0.75, "测试1失败:成功率"

# 测试 2:空列表,不能崩溃,成功率为 0
summary = analyze_logs([])
assert summary["total"] == 0, "测试2失败:总数"
assert summary["success_rate"] == 0, "测试2失败:空列表成功率"

# 测试 3:用真实 logs.txt 走完整流程,对照 Day 3 的预期数字
log_file = Path(__file__).resolve().parent / "logs.txt"
summary = analyze_logs(parse_logs(read_logs(log_file)))
assert summary ["total"] == 8, "测试3失败:总数"
assert summary["success"] == 5, "测试3失败:成功数"
assert summary["failed"] == 3, "测试3失败:失败数"
assert summary["total_duration"] == 113, "测试3失败:总耗时"
assert summary["success_rate"] == 0.625, "测试3失败:成功率"

print("全部通过")

