from sqlalchemy.exc import SQLAlchemyError, IntegrityError
from contextlib import contextmanager
from database import SessionLocal
import logging
from model.class_stu import ClassStu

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

class ClassStuDao:
    @staticmethod
    def add_class_stu(class_stu_data: list[ClassStu]) -> dict:
        """添加班级学生关联"""
        with get_db_session() as db:
            try:
                db.add_all(class_stu_data)
                db.flush()  # 确保数据写入数据库
                return {"status": "20000", "message": "Class student added successfully."}
            except IntegrityError as ie:
                logger.error(f"Integrity error while adding class student: {ie}")
                return {"status": "30001", "message": "Integrity error occurred."}
            except SQLAlchemyError as sae:
                logger.error(f"Database error while adding class student: {sae}")
                return {"status": "30002", "message": "Database error occurred."}
            except Exception as e:
                logger.error(f"Unexpected error while adding class student: {e}")
                return {"status": "30003", "message": "An unexpected error occurred."}
            
    @staticmethod
    def get_class_stu_by_select_id(select_id: str) -> ClassStu | None:
        """通过select_id获取班级学生关联"""
        with get_db_session() as db:
            try:
                return db.query(ClassStu).filter(ClassStu.select_id == select_id).first()
            except SQLAlchemyError as sae:
                logger.error(f"Database error while retrieving class student: {sae}")
                return None

    @staticmethod
    def get_class_stu_by_stu_id(stu_id: str) -> dict:
        """通过stu_id获取班级学生关联列表"""
        with get_db_session() as db:
            try:
                class_stu_list: list[ClassStu] = db.query(ClassStu).filter(ClassStu.stu_id == stu_id).all()
                # 将 SQLAlchemy 对象转换为字典列表
                class_stu_dict_list = [cs.to_dict() for cs in class_stu_list]
                return {"status": "20000", "data": class_stu_dict_list}
            except SQLAlchemyError as sae:
                logger.error(f"Database error while retrieving class students: {sae}")
                return {"status": "30002", "message": "Database error occurred."}
