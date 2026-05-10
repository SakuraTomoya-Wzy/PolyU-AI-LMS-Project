from dao.assign_dao import AssignDao
from schema.assign_submit import GetAssignScoreByUserIDAndAssignID, InsertAssignSubmit, PiGai, SubmitAssign,UpdateAssignSubmitByUUID
from model.assign_submit import AssignSubmit
import uuid

class AssignService:
    def __init__(self):
        self.dao = AssignDao()

    def insert_assign_submit(self, assign_submit_data: SubmitAssign) -> dict:
        return self.dao.insert_assign_submit(assign_submit_data)

    def select_submit_by_assign_uuid(self, assign_uuid: str) -> dict:
        return self.dao.select_submit_by_assign_uuid(assign_uuid)
    
    def select_submit_by_user_id_and_assign_id(self, user_id: str, assign_id: str) -> dict:
        return self.dao.select_submit_by_user_id_and_assign_id(user_id, assign_id)
    
    def update_assign_submit_by_uuid(self, data: PiGai) -> dict:
        return self.dao.update_assign_submit_by_uuid(data)
    
    def delete_assign_submit_by_uuid(self, uuid: str) -> dict:
        return self.dao.delete_assign_submit_by_uuid(uuid)
    
    def select_submit_by_teacher_id_course_id_week_id(self, teacher_id: str, course_id: str, week_id: str) -> dict:
        return self.dao.select_submit_by_teacher_id_course_id_week_id(teacher_id, course_id, week_id)