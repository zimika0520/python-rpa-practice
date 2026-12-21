import json
import os

from dotenv import load_dotenv
from openai import OpenAI

MODEL = "deepseek-flash"

# 1. 准备一个真正的 Python 函数（数据是编的）
FAKE_LOGS = {
    "下载销售报表": (
        "10:00:01 使用账号 rpa_sales 打开 https://erp.example.com/sales\n"
        "10:00:03 页面跳转到 /login\n"
        "10:00:33 Timeout waiting for element: #export-btn"
    ),
    "更新数据库": "09:00:01 连接 10.0.0.5:3306\n09:00:06 Connection refused",
}

FAKE_ACCOUNTS = {
    "rpa_sales": "账号 rpa_sales:密码已于 2026-12-01 过期，需要重置",
}

def get_task_log(task_name: str) -> str:
    return FAKE_LOGS.get(task_name, f"没有找到任务 {task_name} 的日志")

def get_account_status(account: str) -> str:
    return FAKE_ACCOUNTS.get(account, f"没有找到账号 {account}")

#普通字典 .get()后就返回了key对应的value
TOOL_FUNCTIONS = {
    "get_task_log": get_task_log,
    "get_account_status": get_account_status,
}

# 2. 用 JSON Schema 向模型"介绍"这个函数
TOOLS = [
    #查询日志tool
    {
        "type": "function",
        #函数
        "function": {
            "name": "get_task_log",
            "description": "查询某个 RPA 任务最近一次运行的日志",
            "parameters": {#参数变量条件
                "type": "object",#字典
                "properties": {#属性
                    "task_name": {"type": "string", "description": "任务名称，例如：下载销售报表"},
                },
                #必须的
                "required": ["task_name"],
            },
        },
    },
    #查询账号状态tool
    {
        "type": "function",
        "function": {
            "name": "get_account_status",
            "description": "查询 RPA 机器人使用的账号状态，比如密码是否过期、是否被锁定",
            "parameters": {
                "type": "object",
                "properties": {
                    "account": {"type": "string", "description": "账号名,例如:rpa_sales"},
                },
                "required": ["account"],
            },
        },
    },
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

    MAX_STEPS = 5 #最多5步,模型刹车
    for step in range(1, MAX_STEPS + 1):
        #发给模型后，模型就知道工具的名称和参数
        response = client.chat.completions.create(model=MODEL, messages=messages, tools=TOOLS)
        msg = response.choices[0].message

        if not msg.tool_calls:
            print(f"[第 {step} 步] 最终回答:\n{msg.content}")
            return

        messages.append(msg)
        for call in msg.tool_calls:
            #从tool_calls中取出函数名,决定调用哪个工具
            name = call.function.name
            #传入的 比如task_name: "下载销售报表" 和account: "rpa_sales"
            args = json.loads(call.function.arguments) #字符串转字典
            func = TOOL_FUNCTIONS.get(name)#字典才有.get()，对应键的value
            #（**args）关键词参数，键:值变成键=值传入
            #result是调用的日志或者账号状态
            if func is None:#对照表查不到这个函数
                result = f"未知工具: {name}"
            else:
                try:
                    result = func(**args)
                except Exception as e:#Exception是所有异常的基类
                    result = f"工具出错: {type(e).__name__}: {e}"#先取出类型，然后再取出__name__
            print(f"[第 {step} 步] 调用 {name}({args}) -> {result!r}")#！r就是用repr()函数返回一个对象的string格式
            #第四个角色tool写入messages
            messages.append({"role": "tool", "tool_call_id": call.id, "content": result})

    print(f"已达到最大步数 {MAX_STEPS}，停止。")

if __name__ == "__main__":
    main()