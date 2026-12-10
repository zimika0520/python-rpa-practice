logs = [
    "2026-11-26 09:00:12 | 下载报表 | SUCCESS | 12",
    "2026-11-26 09:03:25 | 更新数据库 | FAILED | 20",
    "2026-11-26 09:05:10 | 生成业务日报 | SUCCESS | 8",
    "2026-11-26 09:06:30 | 发送邮件 | SUCCESS | 5",
    "2026-11-26 09:10:42 | 数据清洗 | FAILED | 15",
    "2026-11-26 09:12:15 | 客户数据同步 | SUCCESS | 18"
]


def parse_log(line):
    parts = line.split("|")
    #没想到的地方
    if len(parts) != 4:
        return None

    time = parts[0].strip()
    task_name = parts[1].strip()
    status = parts[2].strip().upper()
    #防止报错try一下
    try:
        duration = int(parts[3].strip())
    except ValueError:
        return None

    if status not in ["SUCCESS", "FAILED"]:
        return None

    return {
        "time": time,
        "task_name": task_name,
        "status": status,
        "duration": duration
    }


def parse_logs(logs):
    records = []

    for line in logs:
        record = parse_log(line)

        if record is not None:
            records.append(record)

    return records


def analyze_logs(records):
    total = len(records)
    success = 0
    failed = 0
    total_duration = 0

    for record in records:
        if record["status"] == "SUCCESS":
            success += 1
        elif record["status"] == "FAILED":
            failed += 1

        total_duration += record["duration"]

    if total == 0:
        success_rate = 0
    else:
        success_rate = success / total * 100

    return {
        "total": total,
        "success": success,
        "failed": failed,
        "total_duration": total_duration,
        "success_rate": round(success_rate, 2)
    }


def main():
    records = parse_logs(logs)
    report = analyze_logs(records)

    print("===== RPA 日志分析报告 =====")
    print(f"任务总数：{report['total']}")
    print(f"成功任务：{report['success']}")
    print(f"失败任务：{report['failed']}")
    print(f"总执行耗时：{report['total_duration']} 秒")
    print(f"成功率：{report['success_rate']:.2f}%")

    print("\n===== 任务详情 =====")

    for record in records:
        print(
            f"{record['time']} | "
            f"{record['task_name']} | "
            f"{record['status']} | "
            f"{record['duration']} 秒"
        )


if __name__ == "__main__":
    main()