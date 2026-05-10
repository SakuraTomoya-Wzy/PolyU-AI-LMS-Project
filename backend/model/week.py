from typing import List
from database import Base
from sqlalchemy import Column, Text
from sqlalchemy.dialects.postgresql import JSONB


class Week (Base):
    __tablename__ = "week"

    # 主键
    course_week_id= Column(Text, primary_key=True)

    course_id = Column(Text, nullable=False)
    week_id = Column(Text, nullable=False)
    week_title = Column(Text, nullable=False)
    materials = Column(JSONB, nullable=True)
    assignments = Column(JSONB, nullable=True)
    quizzes = Column(JSONB, nullable=True)
    surveys = Column(JSONB, nullable=True)