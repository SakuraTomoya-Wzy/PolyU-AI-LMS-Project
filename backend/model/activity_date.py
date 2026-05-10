from sqlalchemy import Column, String, Text
from database import Base


class Activity_Date(Base):
    __tablename__ = "activity_date"
    start_time = Column(Text, nullable=False)
    end_time = Column(Text, nullable=False)
    activity_id = Column(Text, nullable=False)
    finish_time = Column(Text, nullable=False)
    user_id = Column(Text, nullable=False)

    # 复合主键
    user_id_activity_id = Column(Text, primary_key=True)
