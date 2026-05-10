from sqlalchemy import Column, Text
from database import Base


class AssignSubmit(Base):
    __tablename__ = "assign_submit"

    uuid = Column(Text, primary_key=True)

    file_url = Column(Text, nullable=True)
    file_name = Column(Text, nullable=True)
    submit_date = Column(Text, nullable=True)
    score= Column(Text, nullable=True)
    feedback= Column(Text, nullable=True)
    course_id= Column(Text, nullable=True)
    week_id= Column(Text, nullable=True)
    assign_uuid= Column(Text, nullable=True)
    user_id= Column(Text, nullable=True)
    course_name= Column(Text, nullable=True)
    user_name= Column(Text, nullable=True)
    teacher_id= Column(Text, nullable=True)
    teacher_name= Column(Text, nullable=True)
