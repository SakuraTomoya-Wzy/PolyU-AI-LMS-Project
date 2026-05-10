from database import Base
from sqlalchemy import Column,Text,ARRAY    

class SuveryQ(Base):
    __tablename__ = "suvery_q"

    uuid = Column(Text, primary_key=True)

    suvery_id = Column(Text, nullable=True)
    suvery_name = Column(Text, nullable=True)
    suvery_time = Column(Text, nullable=True)
    suvery_score = Column(Text, nullable=True)
    suvery_status = Column(Text, nullable=True)
    suvery_question_number = Column(Text, nullable=True)
    q_question = Column(Text, nullable=True)
    q_options = Column(ARRAY(Text), nullable=True)
    q_correct_answer = Column(Text, nullable=True)
    q_type = Column(Text, nullable=True)
    q_score = Column(Text, nullable=True)