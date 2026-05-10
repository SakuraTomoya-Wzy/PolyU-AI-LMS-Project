from dao.activity_date_dao import ActivityDateDao
from schema.activity_date import AddActivityDate


class ActivityDateService:
    def __init__(self):
        self.dao = ActivityDateDao()

    def UpdateActivityDate(self, activity_date: AddActivityDate) -> dict:
        return self.dao.UpdateActivityDate(activity_date)
    
    def get_all_time_group_by_activity_id(self) -> dict:
        return self.dao.get_all_time_group_by_activity_id()
    
    def insert_activity_date(self, activity_date: AddActivityDate) -> dict:
        return self.dao.insert_activity_date(activity_date)
    
    def select_activity_date_by_user_id(self, user_id: str) -> dict:
        return self.dao.select_activity_date_by_user_id(user_id)
    
    