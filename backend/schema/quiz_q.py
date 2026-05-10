from pydantic import BaseModel
from typing import List

class UpdateQuizQ(BaseModel):
    uuid: str
    quiz_id: str
    quiz_name: str
    quiz_time: str
    quiz_score: str
    quiz_status: str
    quiz_question_number: str
    q_question: str
    q_options: list[str]
    q_correct_answer: str
    q_type: str
    q_score: str

class UpdateQuizQList(BaseModel):
    id: str
    name: str
    time: str
    score: str
    status: str
    description: str
    questions_number: str
    quizzes: List[UpdateQuizQ]

class SelectQuizByID(BaseModel):
    quiz_id: str