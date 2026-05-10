from database import Base
from sqlalchemy import Column, Text, ARRAY
from sqlalchemy.dialects.postgresql import JSONB


class SubmitSurvey(Base):
    __tablename__ = "submit_survey"

    uuid = Column(Text, primary_key=True)
    user_id = Column(Text, nullable=True)
    survey_id = Column(Text, nullable=True)
    survey_title = Column(Text, nullable=True)
    course = Column(Text, nullable=True)
    total_questions = Column(Text, nullable=True)
    answered_count = Column(Text, nullable=True)
    questions_and_answers = Column(JSONB, nullable=True)
