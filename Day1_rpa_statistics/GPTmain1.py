
tasks = [
    {"name": "下载销售报表", "status": "success", "duration": 12},
    {"name": "处理客户数据", "status": "failed", "duration": 20},
    {"name": "生成业务日报", "status": "success", "duration": 8},
    {"name": "发送邮件", "status": "success", "duration": 5},
    {"name": "更新数据库", "status": "failed", "duration": 15}
]


def count_tasks(tasks):
    return len(tasks)


def count_status(tasks):
    success_count = 0
    failed_count = 0

    for task in tasks:
        if task["status"] == "success":
            success_count += 1
        elif task["status"] == "failed":
            failed_count += 1

    return success_count, failed_count


def calculate_success_rate(success_count, total_count):
    if total_count == 0:
        return 0.0

    return success_count / total_count * 100


def main():
    total = count_tasks(tasks)

    success, failed = count_status(tasks)

    rate = calculate_success_rate(success, total)

    print("===== RPA任务运行统计报告 =====")
    print(f"任务总数：{total}")
    print(f"成功数量：{success}")
    print(f"失败数量：{failed}")
    print(f"成功率：{rate:.2f}%")

    print("\n===== 任务详情 =====")

    for task in tasks:
        print(
            f"{task['name']} - "
            f"{task['status']} - "
            f"{task['duration']}秒"
        )


if __name__ == "__main__":
    main()


