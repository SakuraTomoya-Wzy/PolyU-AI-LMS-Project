import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
from typing import Generator
# 加载环境变量
load_dotenv()

# PostgreSQL 17 数据库连接配置
# 从环境变量读取
DATABASE_URL = os.getenv("DATABASE_URL")

# 创建数据库引擎
engine = create_engine(
    DATABASE_URL,
    # PostgreSQL 特定的连接池配置
    pool_size=10,           # 连接池大小
    max_overflow=20,        # 最大溢出连接数
    pool_pre_ping=True,     # 连接前先ping，检查连接是否有效
    pool_recycle=3600,      # 连接回收时间（秒）
    echo=False,             # 是否打印SQL语句，调试时可设为True
    future=True             # 使用 SQLAlchemy 2.0 风格
)

# 创建会话工厂
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
    expire_on_commit=False  # 防止提交后对象过期
)

# 创建基类
Base = declarative_base()

# 获取数据库会话的依赖项
def get_db() -> Generator:
    """
    FastAPI 依赖项，用于获取数据库会话
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()