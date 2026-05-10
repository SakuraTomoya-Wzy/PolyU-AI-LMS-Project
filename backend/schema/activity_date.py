from pydantic import BaseModel

class AddActivityDate(BaseModel):
    start_time : str
    end_time : str
    activity_id : str
    finish_time : str
    user_id : str
    user_id_activity_id : str

class ActivityID(BaseModel):
    activity_id : str

    