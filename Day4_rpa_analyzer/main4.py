import logging
from pathlib import Path

from file_handler import read_logs,export_records,export_summary
from log_parser import parse_logs
from analyzer import analyze_logs

BASE_DIR = Path(__file__).resolve().parent
LOG_FILE = BASE_DIR / "logs.txt"
OUTPUT_DIR = BASE_DIR / "output"
LOG_DIR = BASE_DIR / "logs"

def main(): 
    LOG_DIR.mkdir(parents=True, exist_ok=True)

    logging.basicConfig(
        filename=LOG_DIR / "app.log",
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        encoding="utf-8",
    )
    

    logging.info("程序开始")

    try:
        readlogs = read_logs(LOG_FILE)
    except FileNotFoundError:
        print(f"文件不存在:{LOG_FILE}")
        logging.error(f"文件不存在:{LOG_FILE}")
        return
    
    logging.info("读取成功")
    parsedlogs = parse_logs(readlogs)
    logging.info(f"读取{len(readlogs)}行,有效{len(parsedlogs)}行")
    
    analyzed = analyze_logs(parsedlogs)
    OUTPUT_DIR.mkdir(parents=True,exist_ok=True)
    export_records(parsedlogs,OUTPUT_DIR / "task_details.csv")
    export_summary(analyzed,OUTPUT_DIR / "summary.csv")
    print(f"日志分析完成，结果已导出到 {OUTPUT_DIR / 'task_details.csv'} 和 {OUTPUT_DIR / 'summary.csv'}")
    logging.info(f"日志分析完成，结果已导出到 {OUTPUT_DIR / 'task_details.csv'} 和 {OUTPUT_DIR / 'summary.csv'}")

if __name__ == "__main__":
    main()
