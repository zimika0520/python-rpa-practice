import csv
from pathlib import Path
def read_logs(file_path:Path) -> list[str]:
    logs = []
    with open(file_path,"r",encoding="utf-8") as file:
        for line in file :
             line = line.strip()
             if line != "":
                logs.append(line)
        return logs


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



