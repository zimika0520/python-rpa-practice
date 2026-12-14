import json
import time
from collections import Counter
from pathlib import Path

import requests

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_FILE = BASE_DIR / "output" / "todo_stats.json"
URL = "https://jsonplaceholder.typicode.com/todos9999"


#取数据（带超时和重试）
#默认是3
def fetch_todos(retries: int = 3) -> list[dict]:
    for attempt in range(1, retries + 1):
        try:
            resp = requests.get(URL, timeout=10)
            resp.raise_for_status()
            return resp.json()
        except (requests.exceptions.Timeout, requests.exceptions.ConnectionError):
            if attempt == retries:
                raise
            print(f"第 {attempt} 次失败,{attempt} 秒后重试")
            time.sleep(attempt)


def summarize(todos: list[dict]) -> dict:
    total_by_user = Counter([t["userId"] for t in todos])
    done_by_user = Counter([t["userId"] for t in todos if t["completed"]])

    by_user = {
        uid: {"total": total, "completed": done_by_user[uid]}
        for uid, total in total_by_user.items()
    }
    return {
        "total": len(todos),
        "completed": sum(done_by_user.values()),
        "by_user": by_user,
    }

print(summarize(fetch_todos()))


def main():
    try:
        #获取数据
        todos = fetch_todos()
    except requests.exceptions.RequestException as e:
        print(f"获取数据失败:{e}")
        return

    stats = summarize(todos)

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(stats, f, ensure_ascii=False, indent=2)
    print(f"已保存到 {OUTPUT_FILE}")


if __name__ == "__main__":
    main()


