# Python RPA 实践

用 Python 处理 RPA 任务的运行日志:解析、清洗、统计、导出报表,并配套日志记录与自动化测试。

## 项目背景

我在实习中负责维护影刀 RPA 流程,日常需要查看运行日志,判断哪些任务失败、耗时多久。
我用 Python 把这个过程做成了可重复运行的工具,从读取日志到输出报表,逐步加入工程化实践。

## 学习路线

| Day | 主题 | 关键技术 |
|---|---|---|
| 1 | RPA 任务统计 | List、Dict、函数 |
| 2 | 日志解析 | 字符串处理、数据清洗 |
| 3 | 文件读写与 CSV | open、csv、ETL |
| 4 | 工程化 | pathlib、try/except、logging、模块拆分 |
| 5 | 自动化测试 | assert、pytest、类型提示 |
| 6 | 数据统计与 JSON | json、Counter、defaultdict、推导式 |

## 如何运行

```bash
git clone https://github.com/zimika0520/python-rpa-practice.git
cd python-rpa-practice
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

运行日志统计:

```bash
cd Day6_rpa_stats
python stats.py
```

运行测试:

```bash
cd Day5_rpa_tests
python -m pytest test_all.py -v
```

## 收获

- 在练习中模拟真实业务,加深了我对 Python 业务落地的理解。
- 用 `pytest` 把手动对数字变成自动检查,并亲自发现过一个不报错但结果错误的 bug。