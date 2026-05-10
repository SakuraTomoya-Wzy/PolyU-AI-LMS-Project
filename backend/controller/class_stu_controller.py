from fastapi import APIRouter
from fastapi import Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

from service.user_service import UserService
from service.class_stu_service import ClassStuService
from schema.class_stu import ClassStuListReq

router = APIRouter()
security = HTTPBearer()
user_service = UserService()
class_stu_service = ClassStuService()

@router.post("/add_class_stu")
def add_class_stu(req: ClassStuListReq, credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    # 解析token获取用户信息
    payload = user_service.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}
    
    result = class_stu_service.add_class_stu(req)
    message = ""
    if result.get("status") == "20000":
        message = "班级学生关联添加成功"
    elif result.get("status") == "30001":
        message = "数据完整性错误"
    elif result.get("status") == "30002":
        message = "数据库错误"
    else:
        message = "未知错误"

    return {
        "code": result.get("status"),
        "message": message,
    }
    

@router.post("/class_stu/get_my_class")
def get_my_class(credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    # 解析token获取用户信息
    payload = user_service.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}

    stu_id = payload.get("payload").get("user_id")
    result = class_stu_service.get_class_stu_by_stu_id(stu_id)
    if result.get("status") == "20000":
        return {
            "code": "20000",
            "message": "获取班级学生关联成功",
            "data": result.get("data"),
        }
    else:
        return {
            "code": result.get("status"),
            "message": "获取班级学生关联失败",
        }

    
    