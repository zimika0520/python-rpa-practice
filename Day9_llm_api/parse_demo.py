import json

samples = [
    '{"cause": "网络超时", "severity": "low"}',
    '```json\n{"cause": "网络超时", "severity": "low"}\n```',
    '好的,分析如下:{"cause": "网络超时", "severity": "low"}',
]

for s in samples:
    try:
        data = json.loads(s)
        print("成功", data["cause"])
    except json.JSONDecodeError as e:
        print("失败", e)