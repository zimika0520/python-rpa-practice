import sqlite3 #Python自带的数据库模块
from pathlib import Path

DB_FILE = Path(__file__).resolve().parent / "output" / "rpa.db"

ROWS = [
    # task_name, account, status, error, duration_seconds, run_date
    ("下载销售报表", "rpa_sales", "success", None, 42, "2026-11-29"),
    ("下载销售报表", "rpa_sales", "failed", "Timeout waiting for element: #export-btn", 33, "2026-12-01"),
    ("下载销售报表", "rpa_sales", "failed", "Timeout waiting for element: #export-btn", 33, "2026-12-02"),
    ("导出客户名单", "rpa_sales", "failed", "Timeout waiting for element: #customer-list", 33, "2026-12-02"),
    ("更新数据库", "rpa_db", "success", None, 12, "2026-12-01"),
    ("更新数据库", "rpa_db", "failed", "Connection refused: 10.0.0.5:3306", 5, "2026-12-02"),
    ("发送邮件", "rpa_mail", "success", None, 3, "2026-12-01"),
    ("发送邮件", "rpa_mail", "success", None, 4, "2026-12-02"),
]


def main():
    #连接，建表
    DB_FILE.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_FILE)
    conn.execute("DROP TABLE IF EXISTS task_runs") #execute执行
    #not null不能为空 text文字
    #列名 类型 规则
    conn.execute("""
        CREATE TABLE task_runs (
            id INTEGER PRIMARY KEY,
            task_name TEXT NOT NULL,
            account TEXT NOT NULL,
            status TEXT NOT NULL,
            error TEXT,
            duration_seconds INTEGER,
            run_date TEXT NOT NULL
        )
    """)
    #插数据,保存,检查
    #INSERT INTO 表名 (列1, 列2) VALUES (值1, 值2)
    conn.executemany(
        "INSERT INTO task_runs (task_name, account, status, error, duration_seconds, run_date) VALUES (?, ?, ?, ?, ?, ?)",
        ROWS,
    )
    conn.commit()#保存
    #fetchone fetch取one
    #(8,)取fetchone  [0]就是取了元组的第一个8
    count = conn.execute("SELECT COUNT(*) FROM task_runs").fetchone()[0]
    print(f"已写入 {count} 条到 {DB_FILE}")
    conn.close()


if __name__ == "__main__":
    main()