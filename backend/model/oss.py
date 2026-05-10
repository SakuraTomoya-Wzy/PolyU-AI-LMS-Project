from database import Base
from sqlalchemy import Column,Text

class FileStore(Base):
    __tablename__ = "file_store"

    # 主键
    file_name = Column(Text, primary_key=True)

    # 文件信息
    class_id = Column(Text, nullable=False)
    user_id = Column(Text, nullable=False)
    description = Column(Text, nullable=True)