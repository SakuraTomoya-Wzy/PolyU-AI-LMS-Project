from pydantic import BaseModel

class RegisterUser(BaseModel):
    user_id: str
    user_name: str
    user_email: str
    user_pwd: str
    role: str

class LoginUser(BaseModel):
    user_email: str
    user_pwd: str

class UpdatePassword(BaseModel):
    new_pwd: str

class UpdateRole(BaseModel):
    user_id: str
    role: str

class UpdateUserInfo(BaseModel):
    user_id: str
    user_name: str | None = None
    user_email: str | None = None
    student_id: str | None = None
    phone: str | None = None
    bio: str | None = None
    major: str | None = None
    grade: str | None = None

class UserNewToken(BaseModel):
    user_email: str