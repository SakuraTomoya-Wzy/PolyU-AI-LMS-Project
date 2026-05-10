from fastapi import APIRouter
from fastapi import Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from service.user_service import UserService
from service.activity_date_service import ActivityDateService
from schema.activity_date import AddActivityDate

router = APIRouter()
security = HTTPBearer()
ActivityDateService = ActivityDateService()
UserService = UserService()

@router.post("/update_activity_date")
async def update_activity_date(
    activity_date_data: AddActivityDate,
    credentials: HTTPAuthorizationCredentials = Depends(security),
):
    """更新活动时间信息"""
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}

    # 更新活动时间信息
    result = ActivityDateService.UpdateActivityDate(activity_date_data)
    return result

@router.post("/get_all_time_group_by_activity_id")
async def get_all_time_group_by_activity_id(
    credentials: HTTPAuthorizationCredentials = Depends(security),
):
    """获取按活动ID分组的所有时间信息"""
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}

    # 获取按活动ID分组的所有时间信息
    result = ActivityDateService.get_all_time_group_by_activity_id()
    return result

@router.post("/insert_activity_date")
async def insert_activity_date(
    activity_date_data: AddActivityDate,
    credentials: HTTPAuthorizationCredentials = Depends(security),
):
    """插入活动时间信息"""
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}

    # 插入活动时间信息
    result = ActivityDateService.insert_activity_date(activity_date_data)
    return result

@router.post("/select_activity_date_by_user_id")
async def select_activity_date_by_user_id(
    credentials: HTTPAuthorizationCredentials = Depends(security),
):
    """根据用户ID获取活动时间记录，按activity_id分类"""
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}
    user_id = payload.get("payload").get("user_id")

    # 获取用户活动时间记录
    result = ActivityDateService.select_activity_date_by_user_id(user_id)
    return result