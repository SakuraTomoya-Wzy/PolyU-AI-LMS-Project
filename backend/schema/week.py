from typing import Any, List, Dict, Optional
from pydantic import BaseModel

class AddWeek(BaseModel):
    course_week_id: str

    course_id: str
    week_id: str
    title: str
    date: str
    materials: Optional[List[Dict[str, Any]]] = None
    assignments: Optional[List[Dict[str, Any]]] = None
    quizzes: Optional[List[Dict[str, Any]]] = None
    surveys: Optional[List[Dict[str, Any]]] = None
    bei1: Optional[str] = None
    bei2: Optional[str] = None
    bei3: Optional[str] = None
    bei4: Optional[str] = None
    bei5: Optional[str] = None

class WeekUpdateTitle(BaseModel):
    course_week_id: str
    course_id: str
    week_id: str
    title: str
    date: str

class GetWeekByCourseID(BaseModel):
    course_id: str

class UpdateMaterials(BaseModel):
    course_week_id: str
    materials: Optional[List[Dict[str, Any]]] = None

class UpdateHomework(BaseModel):
    course_week_id: str
    assignments: Optional[List[Dict[str, Any]]] = None

class UpdateQuizzes(BaseModel):
    course_week_id: str
    quizzes: Optional[List[Dict[str, Any]]] = None

class UpdateSurveys(BaseModel):
    course_week_id: str
    surveys: Optional[List[Dict[str, Any]]] = None

class UpdateAssignment(BaseModel):
    course_week_id: str
    assignments: Optional[List[Dict[str, Any]]] = None

class GetSurveyQBySurveyID(BaseModel):
    survey_id: str

class SurveyQ(BaseModel):
    uuid : str

    suvery_id: str
    suvery_name : str
    suvery_time : str
    suvery_score : str
    suvery_status : str
    suvery_question_number : str
    q_question : str
    q_options : List[str]
    q_correct_answer : str
    q_type : str
    q_score : str

class UpdateSurveryQList(BaseModel):
    id: str
    name: str
    course: str
    description: str
    course_id: str
    course_name: str
    teacher_name: str
    suverys: List[SurveyQ]

class DeleteSurveyQBySuveryID(BaseModel):
    survey_id: str

class InsertMaterialToWeek(BaseModel):
    course_id: str
    week_id: str
    week_title: str
    material: Optional[List[Dict[str, Any]]] = None

class InsertAssignmentToWeek(BaseModel):
    course_id: str
    week_id: str
    week_title: str
    assignment: Optional[List[Dict[str, Any]]] = None

class InsertQuizToWeek(BaseModel):
    course_id: str
    week_id: str
    week_title: str
    quiz: Optional[List[Dict[str, Any]]] = None

class InsertSurveyToWeek(BaseModel):
    course_id: str
    week_id: str
    week_title: str
    survey: Optional[List[Dict[str, Any]]] = None

class SelectWeekByID(BaseModel):
    course_id: str
    week_id: str

class CourseID(BaseModel):
    course_id: str  

class FileName(BaseModel):
    course_id: str
    week_id: str
    url: str

class TeacherID(BaseModel):
    teacher_id: str

class StudentID(BaseModel):
    student_id: str

class DeleteAssignmentByCourseWeekUUID(BaseModel):
    course_id: str
    week_id: str
    uuid: str