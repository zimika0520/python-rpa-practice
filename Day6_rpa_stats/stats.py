#stats 统计数据
import json
from collections import Counter,defaultdict
from pathlib import Path

from file_handler import read_logs
from log_parser import parse_logs

#确定路径生成文件
BASE_DIR = Path(__file__).resolve().parent
LOG_FILE = BASE_DIR / "logs.txt"
OUTPUT_FILE = BASE_DIR / "output" / "stats.json"


def count_by_status(records:list[dict]) -> dict:
    """统计每种状态各有几条"""
    #counter本身就是一种特别的字典
    return dict(Counter([r["status"] for r in records]))


def avg_duration_by_status(records:list[dict]) -> dict:
    groups = defaultdict(list)
    for r in records:
        groups[r["status"]].append(r["duration"])
    #返回的是group的键值对，然后分别循环把键给status值给d，然后sumd/lend求出状态的平均耗时
    return {status: round(sum(d) / len(d), 2) for status, d in groups.items()}


def failed_task_names(records:list[dict]) -> list[str]:
    return[r["task_name"] for r in records if r["status"]== "FAILED"]


def slowest_tasks(records:list[dict],n:int = 3) -> list[dict]:
    #sorted排序
    ranked = sorted(records, key = lambda r:r["duration"],reverse = True)
    return [{"task_name": r["task_name"],"duration":r["duration"]} for r in ranked[:n]]


def main():
    records = parse_logs(read_logs(LOG_FILE))
    #statistics统计数据
    stats = {
        "status_count":count_by_status(records),
        "avg_duration":avg_duration_by_status(records),
        "failed_tasks":failed_task_names(records),
        "slowest_tasks":slowest_tasks(records)
        }
    #父级没有也创true，exist也创
    OUTPUT_FILE.parent.mkdir(parents= True,exist_ok= True)
    with open(OUTPUT_FILE,"w",encoding="utf-8") as f:
        #indent缩进两行,ensure确保中文保留
        json.dump(stats,f,ensure_ascii=False,indent= 2)
    
    with open(OUTPUT_FILE,"r", encoding="utf-8") as f:
        loaded = json.load(f)
    print(loaded["status_count"])


if __name__ == "__main__":
    main()