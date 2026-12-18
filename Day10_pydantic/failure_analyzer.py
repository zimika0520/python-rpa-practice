import json
import os
from pathlib import Path
from typing import Literal
from dotenv import load_dotenv

import openai
from pydantic import BaseModel, ValidationError
from openai import OpenAI
from llm_utils import extract_json

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_FILE = BASE_DIR / "output" / "analysis.json"
MODEL = "deepseek-flash"

SYSTEM_PROMPT = (
    "你是 RPA 运维专家。根据给出的失败任务,分析原因。"
    "只返回一个 JSON 对象,不要任何其他文字。"
    '格式:{"cause": "一句话原因", "severity": "low 或 medium 或 high", "suggestion": "一句话建议"}'
)

FAILED_TASKS = [
    {"task_name": "下载销售报表", "error": "Timeout waiting for element: #export-btn", "duration_seconds": 30},
    {"task_name": "更新数据库", "error": "Connection refused: 10.0.0.5:3306", "duration_seconds": 5},
    {"task_name": "发送邮件", "error": "Authentication failed: invalid credentials", "duration_seconds": 2},
]

class Analysis(BaseModel):
    cause:str
    severity:Literal["low", "medium", "high"]
    suggestion:str


def analyze_failure(client: OpenAI, task: dict) -> dict| None:
    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": json.dumps(task, ensure_ascii=False)},
            ],
        )
    except openai.AuthenticationError:
        raise
    except openai.APIError as e:
        print(f"调用失败:{task['task_name']},{e}")
        return None

    text = response.choices[0].message.content or ""
    result = extract_json(text)
    # 校验json格式
    if result is None:
        print(f"[校验失败] {task['task_name']}: {text[:200]!r}")
        return None
    # 校验pydantic内容格式
    try:
        return Analysis.model_validate(result)
    except ValidationError as e:
        for err in e.errors():
            print(f"[校验失败] {task['task_name']}: {err['loc'][0]} {err['msg']}")
        return None


def main():
    load_dotenv()
    api_key = os.environ.get("DEEPSEEK_API_KEY")
    if not api_key:
        raise SystemExit("请先在 .env 里设置 DEEPSEEK_API_KEY")
    client = OpenAI(api_key=api_key, base_url="https://api.deepseek.com", timeout=30, max_retries=2)

    rows = []
    for task in FAILED_TASKS:
        result = analyze_failure(client, task)
        rows.append({"task": task, "analysis": result.model_dump() if result else None})
        print(task["task_name"], "->", result)

    ok = sum(1 for r in rows if r["analysis"] is not None)
    print(f"共 {len(rows)} 条,成功 {ok} 条,失败 {len(rows) - ok} 条")

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(rows, f, ensure_ascii=False, indent=2)
    print(f"已保存到 {OUTPUT_FILE}")


if __name__ == "__main__":
    main()