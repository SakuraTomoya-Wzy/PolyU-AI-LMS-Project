from fastapi import APIRouter, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from service.user_service import UserService
from schema.assign_submit import AssignSubmitUUID, GetAssignScoreByUserIDAndAssignID, InsertAssignSubmit, GetAssignSubmitByAssignID, PiGai, SubmitAssign, TeacherID, UpdateAssignSubmitByUUID, UserAndAssign
from service.assign_service import AssignService
from schema.assign_submit import AssignUUID

router = APIRouter()
security = HTTPBearer()
assign_service = AssignService()
user_service = UserService()

@router.post("/insert_assign_submit")
def insert_assign_submit(assign_submit: SubmitAssign, credentials: HTTPAuthorizationCredentials = Depends(security)):    
    # 解析token获取用户信息
    payload = user_service.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}
    result = assign_service.insert_assign_submit(assign_submit)
    return result

@router.post("/select_submit_by_assign_uuid")
def select_submit_by_assign_uuid(assign_uuid: AssignUUID, credentials: HTTPAuthorizationCredentials = Depends(security)):
    # 解析token获取用户信息
    payload = user_service.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}
    result = assign_service.select_submit_by_assign_uuid(assign_uuid.assign_uuid)
    return result

@router.post("/select_submit_by_user_id_and_assign_id")
def select_submit_by_user_id_and_assign_id(data: UserAndAssign, credentials: HTTPAuthorizationCredentials = Depends(security)):
    # 解析token获取用户信息
    payload = user_service.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}
    result = assign_service.select_submit_by_user_id_and_assign_id(data.user_id, data.assign_uuid)
    return result

@router.post("/update_assign_submit_by_uuid")
def update_assign_submit_by_uuid(data: PiGai, credentials: HTTPAuthorizationCredentials = Depends(security)):
    # 解析token获取用户信息
    payload = user_service.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}
    result = assign_service.update_assign_submit_by_uuid(data)
    return result

@router.post("/delete_assign_submit_by_uuid")
def delete_assign_submit_by_uuid(data: AssignSubmitUUID, credentials: HTTPAuthorizationCredentials = Depends(security)):
    # 解析token获取用户信息
    payload = user_service.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}
    result = assign_service.delete_assign_submit_by_uuid(data.uuid)
    return result

@router.post("/select_submit_by_teacher_id_course_id_week_id")
def select_submit_by_teacher_id_course_id_week_id(data: TeacherID, credentials: HTTPAuthorizationCredentials = Depends(security)):
    # 解析token获取用户信息
    payload = user_service.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}
    result = assign_service.select_submit_by_teacher_id_course_id_week_id(data.teacher_id, data.course_id, data.week_id)
    return result