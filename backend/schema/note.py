from pydantic import BaseModel, ConfigDict
from typing import Optional

class InsertNote(BaseModel):
    note_uuid: str
    title: str
    content: str
    tags: list[str]
    user_id: str
    course_id: str
    week_id: str
    url_file_name: str

class SelectNote(BaseModel):
    course_id: str
    week_id: str
    user_id: str

class NoteUUID(BaseModel):
    note_uuid: str