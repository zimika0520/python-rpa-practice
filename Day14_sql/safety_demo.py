from agent import query_db

for sql in [
    "SELECT COUNT(*) FROM task_runs",
    "DROP TABLE task_runs",
    "SELECT COUNT(*) FROM task_runs",
]:
    print("\nSQL:", sql)
    try:
        print("结果:", query_db(sql))
    except Exception as e:
        print(f"被拦住或出错: {type(e).__name__}: {e}")