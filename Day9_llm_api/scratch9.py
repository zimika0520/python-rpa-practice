import os
import json
from openai import OpenAI

MODEL = "deepseek-flash"
client = OpenAI(
    api_key=os.environ.get("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com",
)

response = client.chat.completions.create(
    model=MODEL,
    messages=[
        {"role": "system", "content": "你是 RPA 运维专家,回答简短,只给结论。"},
        {"role": "user", "content": "任务失败,日志显示 Timeout waiting for element。可能原因?"},
    ],
)
print(response.choices[0].message.content)

