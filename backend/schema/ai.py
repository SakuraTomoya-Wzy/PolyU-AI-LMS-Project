from pydantic import BaseModel

class ChatContent(BaseModel):
    content: str

class ChatInContext(BaseModel):
    messages: list[dict[str, str]]

class FileUrl(BaseModel):
    url: str

class TwoFileUrls(BaseModel):
    url1: str
    url2: str

class GenerateSurvey(BaseModel):
    url: str
    question_count: str

class GeneratePlan(BaseModel):
    course_name: str
    course_description: str
    start_date: str

class GenerateNote(BaseModel):
    user_id: str
    course_id: str
    week_id: str
    url: str
    content: str

class GenerateAssignment(BaseModel):
    user_id: str
    course_id: str
    week_id: str
    url_file_name: str
    content: str

class AIPIGAI(BaseModel):
    assign_title: str
    assign_content: str
    assign_answer: str
    student_answer_file_name_url: str

class AssignID(BaseModel):
    assign_id: str
    student_answer_file_name_url: str