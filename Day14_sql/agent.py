import json
import os
import sqlite3
from init_db import DB_FILE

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

def check_sql(sql: str) -> None:
    #把字符串清干净 .strip()去掉首尾的空格和换行
    # r = right  .rstrip()去掉右边的;
    cleaned = sql.strip().rstrip(";")
    #如果不是SELECT开头startwith 
    if not cleaned.upper().startswith("SELECT"):
        raise ValueError("只允许 SELECT 语句")
    #判断是不是只有一条语句
    #例如SECLECT;DROP TABLE task_runs
    if ";" in cleaned:
        raise ValueError("一次只允许一条语句")

def query_db(sql: str) -> str:
    check_sql(sql)
    #用只读连接数据库
    #ro = read-only  ?配置的是uri uri = true
    conn = sqlite3.connect(f"{DB_FILE.as_uri()}?mode=ro", uri=True)
    try:
        rows = conn.execute(sql).fetchall()
    finally:
        conn.close()
    return str(rows)


#普通字典 .get()后就返回了key对应的value
TOOL_FUNCTIONS = {
    "get_task_log": get_task_log,
    "get_account_status": get_account_status,
    "query_db": query_db,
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
    #查询数据库工具
    {
        "type": "function",
        "function": {
            "name": "query_db",
            #写清工具用途、表名和列名，模型只能看到这里
            "description": (
                "用 SQLite 的 SELECT 语句查询 RPA 运行记录，适合统计次数、平均时长等问题。"
                "表 task_runs 的列:id, task_name(任务名), account(账号), "
                "status(success 或 failed), error(报错，成功时为 NULL), "
                "duration_seconds(运行秒数), run_date(日期，格式 2026-12-01)"
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "sql": {"type": "string", "description": "一条 SELECT 语句"},
                },
                "required": ["sql"],
            },
        },
    },
]

#把提示词和最大步数提到外面变成全局变量
SYSTEM_PROMPT = "你是RPA运维助手,需要时先调用工具查日志,再回答。"
MAX_STEPS = 5
MAX_TURNS = 10 #轮


 
#trim修剪 收下一个列表，返回一个可能变短的列表，根据max_turns
def trim_messages(messages: list) -> list: 
    """保留 system 和最近 MAX_TURNS 轮"""
    #position位置,方位
    #空列表，用来记位置
    user_positions = [] 
    #enumerate枚举
    for i, m in enumerate(messages): 
        #isinstance是不是...实例
        #模型回复的是对象，代码用的字典
        if isinstance(m, dict) and m["role"] == "user":  
            #i是这条用户问题在messages里的下标
            user_positions.append(i)

    if len(user_positions) <= MAX_TURNS:
        return messages

    start = user_positions[-MAX_TURNS]#负数下标是从后往前数
    return [messages[0]] + messages[start:] #slice切片


def run_agent(client: OpenAI, messages: list) -> str:
    #docstring 文档说明
    """处理一个用户问题，返回最终回答"""
    for step in range(1, MAX_STEPS + 1):
        response = client.chat.completions.create(model=MODEL, messages=messages, tools=TOOLS)
        #token
        print(f"[第 {step} 步] 输入 {response.usage.prompt_tokens} tokens,输出 {response.usage.completion_tokens} tokens")
        msg = response.choices[0].message
        messages.append(msg) 

        if not msg.tool_calls:
            return msg.content #返回调用的地方

        for call in msg.tool_calls:
            name = call.function.name
            args = json.loads(call.function.arguments)
            func = TOOL_FUNCTIONS.get(name)
            if func is None:
                result = f"未知工具: {name}"
            else:
                try:
                    result = func(**args)
                except Exception as e:
                    result = f"工具出错: {type(e).__name__}: {e}"
            print(f"  [第 {step} 步] 调用 {name}({args})")
            messages.append({"role": "tool", "tool_call_id": call.id, "content": result})

    return f"已达到最大步数 {MAX_STEPS}，停止。"


def main():
    load_dotenv()
    api_key = os.environ.get("DEEPSEEK_API_KEY")
    if not api_key:
        raise SystemExit("请先在 .env 里设置 DEEPSEEK_API_KEY")
    client = OpenAI(api_key=api_key, base_url="https://api.deepseek.com", timeout=30, max_retries=2)
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    while True:
        #放在while里每次都会重置message
        #messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        #input 停下来打字，按回车返回打的字符串
        question = input("\n你: ").strip() #去掉多余的strip
        if question == "exit":
            break
        if not question:
            continue
        messages.append({"role": "user", "content": question})
        messages = trim_messages(messages)
        answer = run_agent(client, messages)
        print(f"\nAgent: {answer}")
        print(f"(messages 现在有 {len(messages)} 条)")


if __name__ == "__main__":
    main()
