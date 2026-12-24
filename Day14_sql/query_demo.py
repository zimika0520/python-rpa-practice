import sqlite3

from init_db import DB_FILE

conn = sqlite3.connect(DB_FILE)#连接一个库


def run(title: str, sql: str):
    print(f"\n--- {title} ---")
    #执行sql然后里面的sql全部fetch all
    for row in conn.execute(sql).fetchall():
        print(row)


run("1. 所有失败记录", """
    SELECT task_name, error, run_date
    FROM task_runs
    WHERE status = 'failed'
""")

run("2. 每个任务失败了几次", """
    SELECT task_name,COUNT(*)
    FROM task_runs
    WHERE status = 'failed'
    GROUP BY task_name
""")

run("3. 每个账号失败了几次，从多到少", """
    SELECT account, COUNT(*) AS fail_count
    FROM task_runs
    WHERE status = 'failed'
    GROUP BY account
    ORDER BY fail_count DESC
""")

run("4.每个任务平均运行多少秒,从慢到快","""
    SELECT task_name,AVG(duration_seconds) AS avg_seconds
    FROM task_runs
    GROUP BY task_name
    ORDER BY avg_seconds DESC
""")

conn.close()