from fastapi import APIRouter, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from schema.class_schema import CreateClass, UpdateClass, DeleteClass
from service.class_service import ClassService
from service.user_service import UserService

router = APIRouter()
security = HTTPBearer()
class_service = ClassService()
user_service = UserService()

@router.post("/class/add_class")
def add_class(data: CreateClass, credentials: HTTPAuthorizationCredentials = Depends(security)):
    verify = user_service.user_verify(credentials.credentials)
    if verify.get("code") != "20000":
        return {"code": "30000", "message": "invalid token"}
    return class_service.create_class(data)

@router.post("/class/get_all_classes")
def get_all_classes(credentials: HTTPAuthorizationCredentials = Depends(security)):
    verify = user_service.user_verify(credentials.credentials)
    if verify.get("code") != "20000":
        return {"code": "30000", "message": "invalid token"}
    return class_service.get_all_classes()

@router.post("/class/update_class")
def update_class(data: UpdateClass, credentials: HTTPAuthorizationCredentials = Depends(security)):
    verify = user_service.user_verify(credentials.credentials)
    if verify.get("code") != "20000":
        return {"code": "30000", "message": "invalid token"}
    return class_service.update_class(data)

@router.post("/class/delete_class")
def delete_class(data: DeleteClass, credentials: HTTPAuthorizationCredentials = Depends(security)):
    verify = user_service.user_verify(credentials.credentials)
    if verify.get("code") != "20000":
        return {"code": "30000", "message": "invalid token"}
    return class_service.delete_class(data.class_id)

@router.post("/class/get_class_by_id")
def get_class_by_id(data: DeleteClass, credentials: HTTPAuthorizationCredentials = Depends(security)):
    verify = user_service.user_verify(credentials.credentials)
    if verify.get("code") != "20000":
        return {"code": "30000", "message": "invalid token"}
    return class_service.get_class_by_id(data.class_id)

@router.post("/class/get_classes_by_teacher_id")
def get_classes_by_teacher_id(request: dict, credentials: HTTPAuthorizationCredentials = Depends(security)):
    verify = user_service.user_verify(credentials.credentials)
    if verify.get("code") != "20000":
        return {"code": "30000", "message": "invalid token"}
    teacher_id = request.get("teacher_id")
    if not teacher_id:
        return {"code": "30001", "message": "缺少 teacher_id 参数"}
    return class_service.get_classes_by_teacher_id(teacher_id)
