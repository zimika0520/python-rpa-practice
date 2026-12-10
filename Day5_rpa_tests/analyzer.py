#分析日志的函数
def analyze_logs(records:list[dict])-> dict:
    total = len(records)
    success_total = 0
    failed_total = 0
    duration_total = 0
    for task in records:
        duration_total += task["duration"]
        if task["status"] == "SUCCESS":
            success_total += 1
        elif task["status"] == "FAILED":
            failed_total += 1
    if total == 0:
        rate = 0.0
    else:
        rate = success_total / total
    return {
        "total":total,
        "success":success_total,
        "failed":failed_total,
        "total_duration":duration_total,
        "success_rate":rate
    }
