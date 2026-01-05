from dotenv import load_dotenv
import os
from contextlib import contextmanager

import pymysql

load_dotenv()

def _load_mysql_config() -> dict:
    """
    从环境变量读取 MySQL 连接配置。
    必填：MYSQL_HOST、MYSQL_PORT、MYSQL_USER、MYSQL_PASSWORD、MYSQL_DB
    """
    required_keys = ["MYSQL_HOST", "MYSQL_PORT", "MYSQL_USER", "MYSQL_PASSWORD", "MYSQL_DB"]
    missing = [key for key in required_keys if not os.getenv(key)]
    if missing:
        raise RuntimeError(f"缺少 MySQL 配置：{', '.join(missing)}")

    return {
        "host": os.getenv("MYSQL_HOST"),
        "port": int(os.getenv("MYSQL_PORT")),
        "user": os.getenv("MYSQL_USER"),
        "password": os.getenv("MYSQL_PASSWORD"),
        "database": os.getenv("MYSQL_DB"),
        "charset": os.getenv("MYSQL_CHARSET", "utf8mb4"),
        "cursorclass": pymysql.cursors.DictCursor,
        "autocommit": True,
    }


@contextmanager
def get_connection():
    """提供一个上下文管理器，方便其他模块获取 MySQL 连接。"""
    config = _load_mysql_config()
    conn = pymysql.connect(**config)
    try:
        yield conn
    finally:
        conn.close()

def get_history_info():
    """
    查询群组历史信息
    :return:
    """
    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute('SELECT `from`,content from wechat_session_archive where roomid="wrymMtDQAAX5ZgiWn6o0_RJjPRBYJ3yA"')
            return cursor.fetchall()

def init_db():
    """简单测试一下数据库是否可连。"""
    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute("SELECT 1")


if __name__ == "__main__":
    try:
        init_db()
        print("MySQL 数据库连接成功")
        print(get_history_info())
    except Exception as exc:
        print(f"MySQL 数据库连接失败：{exc}")
