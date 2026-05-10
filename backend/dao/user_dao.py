from sqlalchemy.exc import SQLAlchemyError, IntegrityError
from contextlib import contextmanager
from schema.user import RegisterUser, UpdateUserInfo
from model.user import User
from database import SessionLocal
import logging

# 配置日志
logger = logging.getLogger(__name__)

@contextmanager
def get_db_session():
    """数据库会话上下文管理器"""
    db = SessionLocal()
    try:
        yield db
        db.commit()
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()

class UserDao:
    @staticmethod
    def get_user_by_email(user_email: str) -> User | None:
        try:
            with get_db_session() as db:
                return db.query(User).filter(User.user_email == user_email).first()
        except Exception as e:
            logger.error(f"获取用户失败: {str(e)}")
            return None

    @staticmethod
    def user_register(user_data: RegisterUser) -> dict:
        try:
            with get_db_session() as db:
                user = User(**user_data.model_dump())
                db.add(user)
                db.flush()
                return {"code": "20000","message": "注册成功", "user_id": user.user_id}
        except IntegrityError as e:
            logger.error(f"用户重复: {str(e)}")
            return {"code": "20001", "message": str(e)}
        except SQLAlchemyError as e:
            logger.error(f"数据库错误: {str(e)}")
            return {"code": "20002", "message": str(e)}
        except Exception as e:
            logger.error(f"未知错误: {str(e)}")
            return {"code": "20003", "message": str(e)}
    
    @staticmethod
    def select_all_users() -> list[User]:
        try:
            with get_db_session() as db:
                return db.query(User).all()
        except Exception as e:
            logger.error(f"获取所有用户失败: {str(e)}")
            return []

    @staticmethod
    def update_pwd(user_id, new_hashed_pwd) -> dict:
        try:
            with get_db_session() as db:
                result = db.query(User).filter(User.user_id == user_id).update({"user_pwd": new_hashed_pwd})
                return {"code": "20000", "message": "密码更新成功"}
        except Exception as e:
            logger.error(f"更新密码失败: {str(e)}")
            return {"code": "20003", "message": str(e)}

    @staticmethod
    def update_role(user_id, role) -> dict:
        try:
            with get_db_session() as db:
                result = db.query(User).filter(User.user_id == user_id).update({"role": role})
                return {"code": "20000", "message": "角色更新成功"}
        except Exception as e:
            logger.error(f"更新角色失败: {str(e)}")
            return {"code": "20003", "message": str(e)}
    
    @staticmethod
    def update_user_info(update_info: UpdateUserInfo) -> dict:
        try:
            with get_db_session() as db:
                update_data = {k: v for k, v in update_info.model_dump().items() if v is not None and k != "user_id"}
                result = db.query(User).filter(User.user_id == update_info.user_id).update(update_data)
                return {"code": "20000", "message": "用户信息更新成功"}
        except Exception as e:
            logger.error(f"更新用户信息失败: {str(e)}")
            return {"code": "20003", "message": str(e)}