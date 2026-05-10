from sqlalchemy.exc import SQLAlchemyError, IntegrityError
from contextlib import contextmanager
from model.class_model import Class
from database import SessionLocal
import logging

logger = logging.getLogger(__name__)

@contextmanager
def get_db_session():
    db = SessionLocal()
    try:
        yield db
        db.commit()
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


class ClassDao:
    @staticmethod
    def create_class(class_data):
        try:
            with get_db_session() as db:
                course = Class(**class_data.model_dump())
                db.add(course)
                db.commit()  
                return {"code": "20000", "message": "课程创建成功"}
        except IntegrityError as e:
            logger.error(f"课程ID重复: {str(e)}")
            return {"code": "30001", "message": "课程已存在"}
        except SQLAlchemyError as e:
            logger.error(f"数据库错误: {str(e)}")
            return {"code": "30002", "message": str(e)}

    @staticmethod
    def get_all_classes():
        try:
            with get_db_session() as db:
                return db.query(Class).all()
        except Exception as e:
            logger.error(f"获取课程失败: {str(e)}")
            return []

    @staticmethod
    def update_class(class_id, data):
        try:
            with get_db_session() as db:
                # 打印确认数据是否为空
                print(f"更新 class_id={class_id}, 更新字段={data}")

                existing = db.query(Class).filter(Class.class_id == class_id).first()
                if not existing:
                    return {"code": "30003", "message": "未找到该课程"}

                # 只更新非None的字段，防止覆盖成 NULL
                for key, value in data.items():
                    if value is not None: 
                        setattr(existing, key, value)

                db.commit()
                return {"code": "20000", "message": "课程更新成功"}
        except Exception as e:
            logger.error(f"更新课程失败: {str(e)}")
            return {"code": "30003", "message": str(e)}

    @staticmethod
    def delete_class(class_id):
        try:
            with get_db_session() as db:
                db.query(Class).filter(Class.class_id == class_id).delete()
                db.commit()
                return {"code": "20000", "message": "课程删除成功"}
        except Exception as e:
            logger.error(f"删除课程失败: {str(e)}")
            return {"code": "30004", "message": str(e)}

    @staticmethod
    def get_class_by_id(class_id):
        try:
            with get_db_session() as db:
                course = db.query(Class).filter(Class.class_id == class_id).first()
                if not course:
                    return {"code": "30004", "message": "未找到该课程"}
                
                course_dict = {k: v for k, v in course.__dict__.items() if not k.startswith("_")}
                return {"code": "20000", "data": course_dict}
        except Exception as e:
            logger.error(f"查询课程失败: {str(e)}")
            return {"code": "30005", "message": str(e)}

    @staticmethod
    def get_classes_by_teacher_id(teacher_id):
        try:
            with get_db_session() as db:
                courses = db.query(Class).filter(Class.teacher_id == teacher_id).all()
                if not courses:
                    return {"code": "30004", "message": "未找到该教师的课程"}

                data_list = []
                for c in courses:
                    course_dict = {k: v for k, v in c.__dict__.items() if not k.startswith("_")}
                    data_list.append(course_dict)

                return {"code": "20000", "data": data_list}
        except Exception as e:
            logger.error(f"查询教师课程失败: {str(e)}")
            return {"code": "30005", "message": str(e)}


