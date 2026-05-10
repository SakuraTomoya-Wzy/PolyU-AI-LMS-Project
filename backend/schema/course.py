from pydantic import BaseModel, ConfigDict
from typing import Optional

class AddCourse(BaseModel):
    course_id: str
    course_name: str
    teacher_id: str
    teacher_name: str
    course_info: str
    bei1: str

class CourseResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    course_id: str
    course_name: str
    teacher_id: str
    teacher_name: str
    course_info: str
    bei1: str
    bei2: str
    bei3: str
    bei4: str
    bei5: str

class AddSelectCourse(BaseModel):
    course_id: str
    user_id: str
    bei1: str
    bei2: str
    bei3: str
    bei4: str
    bei5: str

class GetCourseByID(BaseModel):
    course_id: str

class InsertCourse(BaseModel):
    course_id: str
    course_name: str
    teacher_id: str
    teacher_name: str
    course_info: str
    start_time: str
    week: str

class DeleteSelectCourseByUserID(BaseModel):
    course_id: str
    user_id: str


class AddOneStuToCourse(BaseModel):
    course_id: str
    user_id: str

class AddManyStuToCourse(BaseModel):
    course_id: str
    user_id_list: list[str]

class CourseID(BaseModel):
    course_id: str

class UserID(BaseModel):
    user_id: str

