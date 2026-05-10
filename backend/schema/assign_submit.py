from pydantic import BaseModel

class InsertAssignSubmit(BaseModel):
    assign_id : str
    user_id : str
    file_url : str
    file_name : str
    submit_date : str
    score : str
    feedback : str
    assign_description : str

class GetAssignSubmitByAssignID(BaseModel):
    assign_id : str 

class UpdateAssignSubmitByUUID(BaseModel):
    uuid : str
    score : str
    feedback : str

class GetAssignScoreByUserIDAndAssignID(BaseModel):
    user_id : str
    assign_id : str


class SubmitAssign(BaseModel):
    user_id : str
    course_id : str
    week_id : str
    assign_uuid : str
    file_url : str
    file_name : str
    submit_date : str

class SavePigai(BaseModel):
    uuid : str
    score : str
    feedback : str

class AssignUUID(BaseModel):
    assign_uuid : str

class UserAndAssign(BaseModel):
    user_id : str
    assign_uuid : str

class PiGai(BaseModel):
    uuid : str

    file_url : str
    file_name : str
    submit_date : str
    score : str
    feedback : str
    course_id : str
    week_id : str
    assign_uuid : str
    user_id : str
    course_name : str
    user_name : str
    teacher_id : str
    teacher_name : str

class AssignSubmitUUID(BaseModel):
    uuid : str

class TeacherID(BaseModel):
    teacher_id : str
    course_id : str
    week_id : str