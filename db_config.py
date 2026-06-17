"""
数据库连接配置
从 .env 文件读取 MySQL 连接参数
"""
import os
from pathlib import Path

# 项目根目录
BASE_DIR = Path(__file__).resolve().parent

def load_env():
    """读取 .env 文件"""
    env_file = BASE_DIR / ".env"
    env_vars = {}
    if env_file.exists():
        try:
            with open(env_file, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if not line or line.startswith("#") or "=" not in line:
                        continue
                    key, _, value = line.partition("=")
                    key = key.strip()
                    value = value.strip().strip("\"'")
                    env_vars[key] = value
        except Exception:
            pass
    return env_vars

# 读取环境变量（优先读系统环境变量，其次 .env 文件）
_env = load_env()

DB_CONFIG = {
    "host": os.getenv("DB_HOST", _env.get("DB_HOST", "localhost")),
    "port": int(os.getenv("DB_PORT", _env.get("DB_PORT", "3306"))),
    "user": os.getenv("DB_USER", _env.get("DB_USER", "root")),
    "password": os.getenv("DB_PASSWORD", _env.get("DB_PASSWORD", "")),
}

def get_connection_url(database=None):
    """生成 SQLAlchemy 连接 URL"""
    pw = DB_CONFIG["password"]
    db = database or ""
    return f"mysql+pymysql://{DB_CONFIG['user']}:{pw}@{DB_CONFIG['host']}:{DB_CONFIG['port']}/{db}"

def get_mysql_args(database=None):
    """返回 mysql CLI 连接参数字典"""
    return {
        "host": DB_CONFIG["host"],
        "port": DB_CONFIG["port"],
        "user": DB_CONFIG["user"],
        "password": DB_CONFIG["password"],
        "database": database or "",
    }

# 快捷函数
def test_connection():
    """测试数据库连接"""
    import subprocess
    host = DB_CONFIG["host"]
    user = DB_CONFIG["user"]
    pw = DB_CONFIG["password"]
    cmd = [
        "C:\\Program Files\\MySQL\\MySQL Server 8.0\\bin\\mysql.exe",
        f"--host={host}",
        f"--user={user}",
        f"--password={pw}",
        "-e", "SELECT CONCAT('Connected as ', CURRENT_USER()) AS status;"
    ]
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
    if result.returncode == 0:
        print("[OK]  MySQL 连接成功")
        print(result.stdout.strip())
    else:
        print("[ERR]  MySQL 连接失败")
        print(result.stderr.strip())


if __name__ == "__main__":
    test_connection()
