logs = [
    "2026-11-26 09:00:12 | 下载报表 | SUCCESS | 12",
    "2026-11-26 09:03:25 | 更新数据库 | FAILED | 20",
    "2026-11-26 09:05:10 | 生成业务日报 | SUCCESS | 8",
    "2026-11-26 09:06:30 | 发送邮件 | SUCCESS | 5",
    "2026-11-26 09:10:42 | 数据清洗 | FAILED | 15",
    "2026-11-26 09:12:15 | 客户数据同步 | SUCCESS | 18"
]


def parse_log(line):
    parts = line.strip().split("|")
    time = parts[0].strip()
    task = parts[1].strip()
    status = parts[2].strip()
    duration = int(parts[3].strip())

    return {
    "time": time,
    "task_name": task,
    "status": status,
    "duration": duration
    }


# sample = "2026-11-26 09:00:12 | 下载报表 | SUCCESS | 12"
# print(parse_log(sample))


def parse_logs(logs):
    result = []
    for line in logs:
        record = parse_log(line)
        result.append(record)
    return result


def analyze_logs(records):
    total = len(records)
    success_num = 0
    fail_num = 0
    duration_num = 0
    for task in records:
        duration_num += task["duration"]
        if task["status"] == "SUCCESS":
            success_num += 1
        elif task["status"] == "FAILED":
            fail_num += 1
    if total == 0:
        rate = 0.0
    else:
        rate = success_num / total

    return {
        "total": total,
        "success": success_num,
        "failed": fail_num,
        "total_duration": duration_num,
        "success_rate": rate
    }


def main():
    # 1. 解析所有原始日志
    result = parse_logs(logs)
    # 2. 统计解析后的数据
    analyze_result = analyze_logs(result)
    # 3. 输出统计报告
    print(f"任务总数：{analyze_result['total']}")
    print(f"成功数量：{analyze_result['success']}")
    print(f"失败数量：{analyze_result['failed']}")
    print(f"总耗时：{analyze_result['total_duration']}秒")
    print(f"成功率：{analyze_result['success_rate']:.2%}")
    # 4. 输出每一条任务详情 相当于遍历
    for task in result:
        print(f"{task['time']} |{task['task_name']}|{task['status']}|{task['duration']}秒")


if __name__ == "__main__":
    main()
    



        















