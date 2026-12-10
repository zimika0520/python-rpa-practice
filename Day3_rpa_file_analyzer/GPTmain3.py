import csv


def read_logs(file_path):
    logs = []

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if line:
                    logs.append(line)

    except FileNotFoundError:
        print(f"文件不存在：{file_path}")
        return []

    return logs


def parse_log(line):
    parts = line.split("|")

    if len(parts) != 4:
        return None

    time = parts[0].strip()
    task_name = parts[1].strip()
    status = parts[2].strip().upper()

    try:
        duration = int(parts[3].strip())
    except ValueError:
        return None

    if status not in ("SUCCESS", "FAILED"):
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


def export_records(records, file_path):
    headers = ["time", "task_name", "status", "duration"]

    with open(file_path, "w", encoding="utf-8-sig", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(headers)

        for record in records:
            writer.writerow([
                record["time"],
                record["task_name"],
                record["status"],
                record["duration"]
            ])


def export_summary(summary, file_path):
    with open(file_path, "w", encoding="utf-8-sig", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["指标", "数值"])
        writer.writerow(["任务总数", summary["total"]])
        writer.writerow(["成功数量", summary["success"]])
        writer.writerow(["失败数量", summary["failed"]])
        writer.writerow(["总耗时（秒）", summary["total_duration"]])
        writer.writerow(["成功率(%)", summary["success_rate"]])


def main():
    logs = read_logs("logs.txt")
    records = parse_logs(logs)
    summary = analyze_logs(records)

    print("===== RPA 日志分析报告 =====")
    print(f"任务总数：{summary['total']}")
    print(f"成功数量：{summary['success']}")
    print(f"失败数量：{summary['failed']}")
    print(f"总耗时：{summary['total_duration']} 秒")
    print(f"成功率：{summary['success_rate']}%")

    export_records(records, "output/task_details.csv")
    export_summary(summary, "output/summary.csv")

    print("报表导出完成！")


if __name__ == "__main__":
    main()



