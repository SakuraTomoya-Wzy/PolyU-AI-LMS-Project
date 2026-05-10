from database import Base
from sqlalchemy import Column, Text


class ClassStu(Base):
    __tablename__ = "class_stu"

    # 属性
    class_id = Column(Text, nullable=False)
    class_name = Column(Text, nullable=False)
    teacher_id = Column(Text, nullable=False)
    stu_id = Column(Text, nullable=False)

    # 组合主键
    select_id = Column(Text, primary_key=True)

    def to_dict(self) -> dict:
        return {
            "class_id": self.class_id,
            "class_name": self.class_name,
            "teacher_id": self.teacher_id,
            "stu_id": self.stu_id,
            "select_id": self.select_id,
        }
