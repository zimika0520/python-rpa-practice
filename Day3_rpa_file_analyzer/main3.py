# with open("Day3/logs.txt","r",encoding="utf-8") as file :
#     lines = file.readlines() #read readline readlines
# print(lines)
# print(type(lines))
# print(len(lines))
import csv
def read_logs(file_path):
    logs = []
# 1. 打开文件
    with open(file_path,"r",encoding="utf-8") as file:
# 2. 逐行读取
        for line in file :
# 3. 清理数据
             line = line.strip()
             if line != "":
                logs.append(line)
        return logs

def parse_log(line):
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


def parse_logs(logs):
    records = []
    for line in logs:
        record = parse_log(line)
        if record is not None:
            records.append(record)
    return records


def analyze_logs(records):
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


def export_records(records,file_path):
    with open (file_path,"w",encoding="utf-8-sig",newline="") as file :
        fieldnames = ["time","task_name","status","duration"]
        writer = csv.DictWriter(file,fieldnames = fieldnames)
        writer.writeheader()
        for task in records:
            writer.writerow(task)


def export_summary(summary,file_path):
    with open (file_path,"w",encoding="utf-8-sig",newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["指标","数值"])
        writer.writerow(["任务总数",summary["total"]])
        writer.writerow(["成功数量", summary["success"]])
        writer.writerow(["失败数量", summary["failed"]])
        writer.writerow(["总耗时(秒)", summary["total_duration"]])
        writer.writerow(["成功率(%)", round(summary["success_rate"] * 100, 2)])


def main():
    readlogs = read_logs("Day3/logs.txt")
    if readlogs == None:
        print("文件不存在")
        return
    parsedlogs = parse_logs(readlogs)
    analyzed = analyze_logs(parsedlogs)
    
    export_records(parsedlogs,"Day3/output/task_details.csv")
    export_summary(analyzed,"Day3/output/summary.csv")
    print("日志分析完成，结果已导出到 Day3/output/task_details.csv 和 Day3/output/summary.csv")

if __name__ == "__main__":
    main() 

    


    


