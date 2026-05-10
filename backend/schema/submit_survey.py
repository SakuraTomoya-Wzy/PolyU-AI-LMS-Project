from typing import Any, List, Dict, Optional
from pydantic import BaseModel

class InsertSubmitSurvey(BaseModel):
    user_id: str
    survey_id: str
    survey_title: str
    course: str
    total_questions: str
    answered_count: str
    questions_and_answers: Optional[List[Dict[str, Any]]] = None

class SurveyID(BaseModel):
    survey_id: str