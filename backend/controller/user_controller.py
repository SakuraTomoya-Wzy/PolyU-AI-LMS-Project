from fastapi import APIRouter
from fastapi import Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

from schema.user import RegisterUser, LoginUser, UpdatePassword,UpdateRole, UpdateUserInfo, UserNewToken
from service.user_service import UserService

router = APIRouter()
security = HTTPBearer()
user_service = UserService()

@router.post("/user_register")
def user_register(user: RegisterUser) -> dict:
    result = user_service.user_register(user)
    return result

@router.post("/user_login")
def user_login(user: LoginUser) -> dict:
    result = user_service.get_user_by_email(user)
    return {"code": result}

@router.post("/user_verify")
def user_verify(credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    result = user_service.user_verify(credentials.credentials)
    return result

@router.post("/new_token")
def new_token(user_email: UserNewToken) -> dict:
    result = user_service.new_token(user_email.user_email)
    return result
    
@router.post("/get_all_users")
def get_all_users(credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    verify = user_service.user_verify(credentials.credentials)
    if verify.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}
    if verify.get("payload").get("role") != "admin":
        return {"code": "20004", "message": "permission denied"}
    result = user_service.get_all_users()
    return result

@router.post("/update_pwd")
def update_pwd(update_password: UpdatePassword, credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    verify = user_service.user_verify(credentials.credentials)
    if verify.get("code") != "20000":
        return {"code": "30000", "message": "invalid token"}
    result = user_service.update_pwd(verify.get("payload").get("user_id"), update_password.new_pwd)
    return result

@router.post("/update_role")
def update_role(user: UpdateRole, credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    verify = user_service.user_verify(credentials.credentials)
    if verify.get("code") != "20000":
        return {"code": "30000", "message": "invalid token"}
    if verify.get("payload").get("role") != "admin":
        return {"code": "30001", "message": "permission denied"}
    result = user_service.update_role(user.user_id, user.role)
    return result

@router.post("/update_user_info")
def update_user_info(update_info: UpdateUserInfo, credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    verify = user_service.user_verify(credentials.credentials)
    if verify.get("code") != "20000":
        return {"code": "30000", "message": "invalid token"}
    result = user_service.update_user_info(update_info)
    return result