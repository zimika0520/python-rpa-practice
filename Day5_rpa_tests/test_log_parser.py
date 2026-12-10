from log_parser import parse_log

# 测试 1:正常的一行,应该解析成字典
result = parse_log("2026-11-29 09:00:12 | 下载报表 | SUCCESS | 12")
assert result == { "time": "2026-11-29 09:00:12",
                   "task_name": "下载报表",
                   "status": "SUCCESS",
                   "duration": 12, }, "正常日志解析失败"

# 测试 2:状态拼错(SUCCES),应该返回 None
result = parse_log("2026-11-29 09:00:12 | 下载报表 | SUCCES | 12")
assert result is None, "测试2失败:状态拼错应该返回 None"
# 测试 3:耗时不是数字(abc),应该返回 None
result = parse_log("2026-11-29 09:00:12 | 下载报表 | SUCCES | abc")
assert result is None, "测试3失败:耗时不是数字应该返回 None"
# 测试 4:字段数不够,应该返回 None
result = parse_log("2026-11-29 09:00:12 | 下载报表")
assert result is None, "测试4失败:字段数不够,应该返回None"
print("全部通过")