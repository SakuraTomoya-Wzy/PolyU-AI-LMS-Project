from schema.user import LoginUser, RegisterUser, UpdateUserInfo
from dao.user_dao import UserDao
from pwd_hash import hash_password_with_salt, verify_password
from jwt_utils import generate_token, verify_token
import uuid


class UserService:
    def __init__(self):
        self.user_dao = UserDao()

    def user_register(self, user: RegisterUser) -> dict:
        # 对密码进行哈希处理
        hashed_pwd = hash_password_with_salt(user.user_pwd)
        user.user_pwd = hashed_pwd
        user.user_id = str(uuid.uuid4())
        user.role = user.role
        return self.user_dao.user_register(user)

    def get_user_by_email(self, user: LoginUser) -> dict:
        user_stored = self.user_dao.get_user_by_email(user.user_email)
        if user_stored:
            if verify_password(user.user_pwd, user_stored.user_pwd):
                token = generate_token(
                    {
                        "user_id": user_stored.user_id,
                        "user_name": user_stored.user_name,
                        "user_email": user_stored.user_email,
                        "role": user_stored.role,
                        "student_id": user_stored.student_id,
                        "phone": user_stored.phone,
                        "bio": user_stored.bio,
                        "major": user_stored.major,
                        "grade": user_stored.grade,
                    }
                )
                return {"code": "20000", "token": token}
            else:
                return {"code": "20002", "message": "wrong password"}
        else:
            return {"code": "20001", "message": "user not found"}

    def new_token(self, user_email: str) -> dict:
        user_stored = self.user_dao.get_user_by_email(user_email)
        if user_stored:
            token = generate_token(
                {
                    "user_id": user_stored.user_id,
                    "user_name": user_stored.user_name,
                    "user_email": user_stored.user_email,
                    "role": user_stored.role,
                    "student_id": user_stored.student_id,
                    "phone": user_stored.phone,
                    "bio": user_stored.bio,
                    "major": user_stored.major,
                    "grade": user_stored.grade,
                }
            )
            return {"code": "20000", "token": token}
        else:
            return {"code": "20001", "message": "user not found"}

    def user_verify(self, token: str) -> dict:
        payload = verify_token(token)
        if payload is None:
            return {"code": "20003", "message": "invalid token"}
        elif payload[0] == False:
            return {"code": "20003", "message": "invalid token"}
        else:
            return {"code": "20000", "payload": payload[1]}

    def get_all_users(self) -> dict:
        users = self.user_dao.select_all_users()
        user_list = []
        for user in users:
            user_info = {
                "user_id": user.user_id,
                "user_name": user.user_name,
                "user_email": user.user_email,
                "role": user.role,
            }
            user_list.append(user_info)
        return {"code": "20000", "users": user_list}

    def update_pwd(self, user_id: str, new_pwd: str) -> dict:
        new_hashed_pwd = hash_password_with_salt(new_pwd)
        return self.user_dao.update_pwd(user_id, new_hashed_pwd)

    def update_role(self, user_id: str, role: str) -> dict:
        return self.user_dao.update_role(user_id, role)

    def update_user_info(self, update_info: UpdateUserInfo) -> dict:
        return self.user_dao.update_user_info(update_info)