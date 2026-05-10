
from sqlalchemy import Column, String
from database import Base

class Class(Base):
    __tablename__ = "class"

    class_id = Column(String(50), primary_key=True, index=True)
    class_name = Column(String(255), nullable=False)
    class_info = Column(String(500))
    class_picture_key = Column(String(255))
    teacher_id = Column(String(50))
    teacher_name = Column(String(100))
    start_time = Column(String(50))
    end_time = Column(String(50))
