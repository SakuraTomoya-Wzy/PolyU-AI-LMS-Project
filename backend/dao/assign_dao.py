import uuid
from sqlalchemy.exc import SQLAlchemyError, IntegrityError
from contextlib import contextmanager
from schema.assign_submit import PiGai, SubmitAssign
from model.course import Course
from database import SessionLocal
import logging
from sqlalchemy.orm.attributes import flag_modified
from model.assign_submit import AssignSubmit
from model.user import User
from model.week import Week
# 修正：导入Course模型
from model.course import Course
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

class AssignDao:
    @staticmethod
    def insert_assign_submit(assign_data: SubmitAssign) -> dict:
        """插入作业提交记录"""
        try:
            with get_db_session() as db:
                # 通过user_id查找user_name
                user = db.query(User).filter(User.user_id == assign_data.user_id).first()
                user_name = user.user_name if user else ""
                
                # 通过course_id查找course_name和teacher_id
                course = db.query(Course).filter(Course.course_id == assign_data.course_id).first()
                course_name = course.course_name if course else ""
                teacher_id = course.teacher_id if course else ""
                
                # 通过teacher_id查找teacher_name
                teacher = db.query(User).filter(User.user_id == teacher_id).first() if teacher_id else None
                teacher_name = teacher.user_name if teacher else ""
                
                # 生成uuid
                submit_uuid = str(uuid.uuid4())
                
                # 转换为AssignSubmit对象并存入数据库
                submit_obj = AssignSubmit(
                    uuid=submit_uuid,
                    file_url=getattr(assign_data, 'file_url', None),
                    file_name=getattr(assign_data, 'file_name', None),
                    submit_date=getattr(assign_data, 'submit_date', None),
                    score=getattr(assign_data, 'score', None),
                    feedback=getattr(assign_data, 'feedback', None),
                    course_id=assign_data.course_id,
                    week_id=getattr(assign_data, 'week_id', None),
                    assign_uuid=getattr(assign_data, 'assign_uuid', None),
                    user_id=assign_data.user_id,
                    course_name=course_name,
                    user_name=user_name,
                    teacher_id=teacher_id,
                    teacher_name=teacher_name
                )
                db.add(submit_obj)
                db.commit()
                db.refresh(submit_obj)
                
                logger.info(f"成功插入作业提交记录，uuid: {submit_uuid}")
                return {
                    "success": True,
                    "uuid": submit_obj.uuid,
                    "user_id": submit_obj.user_id,
                    "user_name": submit_obj.user_name,
                    "course_id": submit_obj.course_id,
                    "course_name": submit_obj.course_name,
                    "teacher_id": submit_obj.teacher_id,
                    "teacher_name": submit_obj.teacher_name,
                    "file_url": submit_obj.file_url,
                    "file_name": submit_obj.file_name,
                    "submit_date": submit_obj.submit_date,
                    "score": submit_obj.score,
                    "feedback": submit_obj.feedback,
                    "week_id": submit_obj.week_id,
                    "assign_uuid": submit_obj.assign_uuid
                }
        except Exception as e:
            logger.error(f"插入作业提交记录失败: {str(e)}")
            return {
                "success": False,
                "error": str(e)
            }
    
    @staticmethod
    def select_submit_by_assign_uuid(assign_uuid: str) -> dict:
        """根据作业UUID查询提交记录"""
        with get_db_session() as db:
            try:
                submits = db.query(AssignSubmit).filter(AssignSubmit.assign_uuid == assign_uuid).all()
                
                submit_list = []
                for submit in submits:
                    submit_list.append({
                        "uuid": submit.uuid,
                        "file_url": submit.file_url,
                        "file_name": submit.file_name,
                        "submit_date": submit.submit_date,
                        "score": submit.score,
                        "feedback": submit.feedback,
                        "course_id": submit.course_id,
                        "week_id": submit.week_id,
                        "assign_uuid": submit.assign_uuid,
                        "user_id": submit.user_id,
                        "course_name": submit.course_name,
                        "user_name": submit.user_name,
                        "teacher_id": submit.teacher_id,
                        "teacher_name": submit.teacher_name
                    })
                
                logger.info(f"成功查询到 {len(submit_list)} 条提交记录，assign_uuid: {assign_uuid}")
                return {
                    "success": True,
                    "submits": submit_list
                }
            except Exception as e:
                logger.error(f"查询提交记录失败: {str(e)}")
                return {
                    "success": False,
                    "error": str(e)
                }
    
    @staticmethod
    def select_submit_by_user_id_and_assign_id(user_id: str, assign_id: str) -> dict:
        """根据用户ID和作业ID查询所有提交记录"""
        with get_db_session() as db:
            try:
                submits = db.query(AssignSubmit).filter(
                    AssignSubmit.user_id == user_id,
                    AssignSubmit.assign_uuid == assign_id
                ).all()
                
                submit_list = []
                for submit in submits:
                    submit_list.append({
                        "uuid": submit.uuid,
                        "file_url": submit.file_url,
                        "file_name": submit.file_name,
                        "submit_date": submit.submit_date,
                        "score": submit.score,
                        "feedback": submit.feedback,
                        "course_id": submit.course_id,
                        "week_id": submit.week_id,
                        "assign_uuid": submit.assign_uuid,
                        "user_id": submit.user_id,
                        "course_name": submit.course_name,
                        "user_name": submit.user_name,
                        "teacher_id": submit.teacher_id,
                        "teacher_name": submit.teacher_name
                    })
                
                logger.info(f"成功查询到 {len(submit_list)} 条提交记录，user_id: {user_id}, assign_id: {assign_id}")
                return {
                    "success": True,
                    "submits": submit_list
                }
            except Exception as e:
                logger.error(f"查询提交记录失败: {str(e)}")
                return {
                    "success": False,
                    "error": str(e)
                }
            
    @staticmethod
    def update_assign_submit_by_uuid(data: PiGai) -> dict:
        """根据UUID更新作业提交记录的评分和反馈"""
        with get_db_session() as db:
            try:
                submit = db.query(AssignSubmit).filter(AssignSubmit.uuid == data.uuid).first()
                if not submit:
                    logger.warning(f"未找到对应的作业提交记录，uuid: {data.uuid}")
                    return {
                        "success": False,
                        "error": "Record not found"
                    }
                
                submit.score = data.score
                submit.feedback = data.feedback
                db.commit()
                
                logger.info(f"成功更新作业提交记录，uuid: {data.uuid}")
                return {
                    "success": True,
                    "uuid": submit.uuid,
                    "score": submit.score,
                    "feedback": submit.feedback
                }
            except Exception as e:
                logger.error(f"更新作业提交记录失败: {str(e)}")
                return {
                    "success": False,
                    "error": str(e)
                }
            
    @staticmethod
    def delete_assign_submit_by_uuid(uuid: str) -> dict:
        """根据UUID删除作业提交记录"""
        with get_db_session() as db:
            try:
                submit = db.query(AssignSubmit).filter(AssignSubmit.uuid == uuid).first()
                if not submit:
                    logger.warning(f"未找到对应的作业提交记录，uuid: {uuid}")
                    return {
                        "success": False,
                        "error": "Record not found"
                    }
                
                db.delete(submit)
                db.commit()
                
                logger.info(f"成功删除作业提交记录，uuid: {uuid}")
                return {
                    "success": True,
                    "message": "Record deleted successfully"
                }
            except Exception as e:
                logger.error(f"删除作业提交记录失败: {str(e)}")
                return {
                    "success": False,
                    "error": str(e)
                }
    
    @staticmethod
    def select_submit_by_teacher_id_course_id_week_id(teacher_id: str, course_id: str, week_id: str) -> dict:
        """根据教师ID、课程ID和周次查询提交记录"""
        with get_db_session() as db:
            try:
                submits = db.query(AssignSubmit).filter(
                    AssignSubmit.teacher_id == teacher_id,
                    AssignSubmit.course_id == course_id,
                    AssignSubmit.week_id == week_id
                ).all()
                
                # 查询week表获取作业标题
                course_week_id = f"{course_id}_{week_id}"
                week_record = db.query(Week).filter(Week.course_week_id == course_week_id).first()
                
                # 构建assign_uuid到title的映射字典
                assign_title_map = {}
                if week_record and week_record.assignments:
                    for assignment_group in week_record.assignments:
                        if isinstance(assignment_group, list):
                            for assignment in assignment_group:
                                if isinstance(assignment, dict):
                                    assign_uuid = assignment.get("uuid")
                                    assign_title = assignment.get("title", "")
                                    if assign_uuid:
                                        assign_title_map[assign_uuid] = assign_title
                        elif isinstance(assignment_group, dict):
                            assign_uuid = assignment_group.get("uuid")
                            assign_title = assignment_group.get("title", "")
                            if assign_uuid:
                                assign_title_map[assign_uuid] = assign_title
                
                submit_list = []
                for submit in submits:
                    # 根据assign_uuid查找对应的title
                    assign_title = assign_title_map.get(submit.assign_uuid, "")
                    
                    submit_list.append({
                        "uuid": submit.uuid,
                        "file_url": submit.file_url,
                        "file_name": submit.file_name,
                        "submit_date": submit.submit_date,
                        "score": submit.score,
                        "feedback": submit.feedback,
                        "course_id": submit.course_id,
                        "week_id": submit.week_id,
                        "assign_uuid": submit.assign_uuid,
                        "assign_title": assign_title,
                        "user_id": submit.user_id,
                        "course_name": submit.course_name,
                        "user_name": submit.user_name,
                        "teacher_id": submit.teacher_id,
                        "teacher_name": submit.teacher_name
                    })
                
                logger.info(f"成功查询到 {len(submit_list)} 条提交记录，teacher_id: {teacher_id}, course_id: {course_id}, week_id: {week_id}")
                return {
                    "success": True,
                    "submits": submit_list
                }
            except Exception as e:
                logger.error(f"查询提交记录失败: {str(e)}")
                return {
                    "success": False,
                    "error": str(e)
                }