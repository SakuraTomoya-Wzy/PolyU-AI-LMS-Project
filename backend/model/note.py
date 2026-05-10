from database import Base
from sqlalchemy import ARRAY, Column, Text

class Note(Base):
    __tablename__ = "note"
    # 主键
    note_uuid=Column(Text, primary_key=True)

    title=Column(Text, nullable=True)
    content=Column(Text, nullable=True)
    tags=Column(ARRAY(Text), nullable=True)
    user_id=Column(Text, nullable=True)
    course_id=Column(Text, nullable=True)
    week_id=Column(Text, nullable=True)
    url_file_name = Column(Text, nullable=True)
