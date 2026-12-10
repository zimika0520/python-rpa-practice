#编写的两个跟日志处理相关的函数
import logging

def parse_log(line:str) -> dict | None:
    parts = line.split("|")
    if len(parts) != 4:
        return None
    time = parts[0].strip()
    task_name = parts[1].strip()
    status = parts[2].strip().upper()
    if status not in ("SUCCESS","FAILED"):
        return None
    try:
        duration = int(parts[3].strip())
    except ValueError:
        return None

    return {
        "time" : time,
        "task_name" : task_name,
        "status" :status,
        "duration" :duration
    }


def parse_logs(logs:list[str]) -> list[dict]:
    records = []
    for line in logs:
        record = parse_log(line)
        if record is not None:
            records.append(record)
        else:
            logging.warning(f"跳过无效日志:{line}")
    return records
