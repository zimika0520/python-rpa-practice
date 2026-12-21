import json
import os

from dotenv import load_dotenv
from openai import OpenAI

MODEL = "deepseek-flash"

# 1. 准备一个真正的 Python 函数（数据是编的）
FAKE_LOGS = {
    "下载销售报表": (
        "10:00:01 打开 https://erp.example.com/sales\n"
        "10:00:03 页面跳转到 /login\n"
        "10:00:33 Timeout waiting for element: #export-btn"
    ),
    "更新数据库": "09:00:01 连接 10.0.0.5:3306\n09:00:06 Connection refused",
}


def get_task_log(task_name: str) -> str:
    return FAKE_LOGS.get(task_name, f"没有找到任务 {task_name} 的日志")


# 2. 用 JSON Schema 向模型"介绍"这个函数
TOOLS = [
    {
        "type": "function",
        #函数
        "function": {
            "name": "get_task_log",
            "description": "查询某个 RPA 任务最近一次运行的日志",
            "parameters": {#参数变量条件
                "type": "object",#字典
                "properties": {
                    "task_name": {"type": "string", "description": "任务名称，例如：下载销售报表"},
                },
                #必须的
                "required": ["task_name"],
            },
        },
    }
]


def main():
    load_dotenv()
    api_key = os.environ.get("DEEPSEEK_API_KEY")
    if not api_key:
        raise SystemExit("请先在 .env 里设置 DEEPSEEK_API_KEY")
    client = OpenAI(api_key=api_key, base_url="https://api.deepseek.com", timeout=30, max_retries=2)

    messages = [
        {"role": "system", "content": "你是RPA运维助手,需要时先调用工具查日志,再回答。"},
        {"role": "user", "content": "下载销售报表为什么失败了？"},
    ]

    # 3. 把工具列表一起发给模型
    response = client.chat.completions.create(model=MODEL, messages=messages, tools=TOOLS)
    msg = response.choices[0].message

    # 4. 模型没点菜：直接回答，结束
    if not msg.tool_calls:
        print("模型直接回答:", msg.content) #模型的回话
        return

    # 5. 模型点菜了：先把这张点菜单记进对话
    messages.append(msg)#模型没有记忆

    # 6. 照着点菜单去厨房做菜
    for call in msg.tool_calls:
        args = json.loads(call.function.arguments)        # 字符串 → 字典
        if call.function.name == "get_task_log":
            result = get_task_log(args["task_name"])
        else:
            result = f"未知工具: {call.function.name}"
        print("执行工具:", call.function.name, args)
        print("工具结果:", repr(result))#日志
        # 7. 把做好的菜端回去，注明是哪张点菜单
        #这里的result是我的日志
        messages.append({"role": "tool", "tool_call_id": call.id, "content": result})

    # 8. 带着日志再问模型一次
    final = client.chat.completions.create(model=MODEL, messages=messages, tools=TOOLS)
    print("最终回答:", final.choices[0].message.content)

if __name__ == "__main__":
    main()