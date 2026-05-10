import uuid
from fastapi import APIRouter
from fastapi import Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from service.user_service import UserService
from service.submit_survey_service import SubmitSurveyService
from schema.submit_survey import InsertSubmitSurvey,SurveyID

router = APIRouter()
security = HTTPBearer()
UserService = UserService()
SubmitSurveyService = SubmitSurveyService()

@router.post("/insertsubmitsurvey")
def insert_submit_survey(
    insertdata: InsertSubmitSurvey,
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    """插入提交的调查问卷数据"""
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}

    # 插入提交的调查问卷数据
    result = SubmitSurveyService.insert_submit_survey(insertdata)
    return result

@router.post("/getcountofsubmitsurvey")
def get_count_of_submit_survey(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    """获取提交的调查问卷数量"""
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}

    # 获取提交的调查问卷数量
    result = SubmitSurveyService.get_count_of_submit_survey()
    return result

@router.post("/getcountsubmitsurveybyuserid")
def get_count_submit_survey_by_user_id(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    """根据用户ID获取提交的调查问卷数量"""
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}
    user_id= payload.get("payload").get("user_id")

    # 根据用户ID获取提交的调查问卷数量
    result = SubmitSurveyService.get_count_submit_survey_by_user_id(user_id)
    return result

@router.post("/getsubmitsurveybysurveyid")
def get_submit_survey_by_survey_id(
    survey_id: SurveyID,
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    """根据调查问卷ID获取提交的调查问卷数据"""
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}

    # 根据调查问卷ID获取提交的调查问卷数据
    result = SubmitSurveyService.get_submit_survey_by_survey_id(survey_id.survey_id)
    return result