from database import Base
from sqlalchemy import Column, Text


class Course(Base):
    __tablename__ = "course"

    # 主键
    course_id = Column(Text, primary_key=True)

    # 课程信息
    course_name = Column(Text, nullable=False)
    teacher_id = Column(Text, nullable=False)
    teacher_name = Column(Text, nullable=False)
    course_info = Column(Text, nullable=True)
    start_time = Column(Text, nullable=False)
    end_time = Column(Text, nullable=False)

class SelectCourse(Base):
    __tablename__ = "select_course"

    # 主键
    course_user_id = Column(Text, primary_key=True)

    # 选课信息
    course_id = Column(Text, nullable=False)
    user_id = Column(Text, nullable=False)
    bei1 = Column(Text, nullable=True)
    bei2 = Column(Text, nullable=True)
    bei3 = Column(Text, nullable=True)
    bei4 = Column(Text, nullable=True)
    bei5 = Column(Text, nullable=True)
