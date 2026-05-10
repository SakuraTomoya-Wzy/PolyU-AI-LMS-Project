from pydantic import BaseModel
from typing import Optional

class ClassBase(BaseModel):
    class_name: str
    class_info: Optional[str] = None
    class_picture_key: Optional[str] = None
    teacher_id: Optional[str] = None
    teacher_name: Optional[str] = None
    start_time: Optional[str] = None
    end_time: Optional[str] = None

class CreateClass(ClassBase):
    class_id: Optional[str] = None

class UpdateClass(ClassBase):
    class_id: str 

class DeleteClass(BaseModel):
    class_id: str
