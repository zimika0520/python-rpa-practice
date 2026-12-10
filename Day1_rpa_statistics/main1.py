def count_tasks(tasks):
    return len(tasks)


def count_status(tasks):
    success_count = 0
    failure_count = 0
    for task in tasks:
        if task["status"] == "success":
            success_count += 1
        else:
            failure_count += 1
    return success_count, failure_count
    



def calculate_success_rate(success_count, total_count):
    rate = 0
    if total_count == 0:
        return 0.0
    else:
        rate = success_count / total_count
    return rate


tasks = []
ttasks = [
    {
        "name": "下载销售报表",
        "status": "success",
        "duration": 12
    },
    {
        "name": "处理客户数据",
        "status": "failed",
        "duration": 20
    },
    {
        "name": "生成业务日报",
        "status": "success",
        "duration": 8
    },
    {
        "name": "发送邮件",
        "status": "success",
        "duration": 5
    },
    {
        "name": "更新数据库",
        "status": "failed",
        "duration": 15
    }
 ]
#tasks是列表
#task每个元素是词典类型
#task[0]["name"]
#task[1]["status"]
total_count = count_tasks(tasks)

success_ct, failure_ct = count_status(tasks)

success_rate = calculate_success_rate(success_ct, total_count)
print(total_count)
print(success_ct)
print(failure_ct)
print(f"{success_rate:.2%}")