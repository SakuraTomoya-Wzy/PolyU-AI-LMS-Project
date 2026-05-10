from dao.submit_survey_dao import SubmitSurveyDao
from schema.submit_survey import InsertSubmitSurvey
from utils.ai import ai_analysis


class SubmitSurveyService:
    def __init__(self):
        self.submit_survey_dao = SubmitSurveyDao()

    def insert_submit_survey(self, insertdata: InsertSubmitSurvey) -> dict:
        return self.submit_survey_dao.insert_submit_survey(insertdata)

    def get_count_of_submit_survey(self) -> dict:
        return self.submit_survey_dao.get_count_of_submit_survey()
    
    def get_count_submit_survey_by_user_id(self, user_id: str) -> dict:
        return self.submit_survey_dao.get_count_submit_survey_by_user_id(user_id)
    
    def get_submit_survey_by_survey_id(self, survey_id: str) -> dict:
        result = self.submit_survey_dao.get_submit_survey_by_survey_id(survey_id)
        analysis = ai_analysis(result)
        return {
            "code": "20000",
            "analysis": analysis
        }