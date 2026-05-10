from database import Base
from sqlalchemy import Column,Text,ARRAY    

class QuizQ(Base):
    __tablename__ = "quiz_q"

    uuid = Column(Text, primary_key=True)

    quiz_id = Column(Text, nullable=True)
    quiz_name = Column(Text, nullable=True)
    quiz_time = Column(Text, nullable=True)
    quiz_score = Column(Text, nullable=True)
    quiz_status = Column(Text, nullable=True)
    quiz_question_number = Column(Text, nullable=True)
    q_question = Column(Text, nullable=True)
    q_options = Column(ARRAY(Text), nullable=True)
    q_correct_answer = Column(Text, nullable=True)
    q_type = Column(Text, nullable=True)
    q_score = Column(Text, nullable=True)