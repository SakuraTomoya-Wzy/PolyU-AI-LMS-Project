from dao.note_dao import NoteDAO
from schema.note import InsertNote, SelectNote

class NoteService:
    def __init__(self):
        self.note_dao = NoteDAO()

    def insert_note(self, note_data: InsertNote) -> dict:
        return self.note_dao.insert_note(note_data)
    
    def select_note_by_course_week_id(self, data: SelectNote) -> dict:
        return self.note_dao.select_note_by_course_week_id(data)
    
    def delete_note_by_uuid(self, note_uuid: str) -> dict:
        return self.note_dao.delete_note_by_uuid(note_uuid)