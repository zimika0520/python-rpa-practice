import json

def extract_json(text: str) -> dict | None:
    start = text.find("{")
    end = text.rfind("}")
    if start == -1 or end == -1 or end < start:
        return None
    try:
        return json.loads(text[start:end + 1])
    except json.JSONDecodeError:
        return None


if __name__ == "__main__":
    samples = [
        '{"cause": "网络超时", "severity": "low"}',
        '```json\n{"cause": "网络超时", "severity": "low"}\n```',
        '好的,分析如下:{"cause": "网络超时", "severity": "low"}',
        "这里根本没有 JSON",
        '{"cause": "网络超时", "severity": ',
    ]
    for s in samples:
        print(extract_json(s))