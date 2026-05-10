from sqlalchemy.exc import SQLAlchemyError, IntegrityError
from contextlib import contextmanager
from schema.user import RegisterUser, UpdateUserInfo
from schema.course import (
    AddManyStuToCourse,
    CourseID,
    DeleteSelectCourseByUserID,
    InsertCourse,
    UserID,
)
from sqlalchemy import func
from database import SessionLocal
import logging
from model.course import Course, SelectCourse
from model.user import User
from datetime import datetime, timedelta
import uuid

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


class CourseDao:
    @staticmethod
    def get_all_courses() -> dict:
        try:
            with get_db_session() as db:
                result = db.query(Course).all()
                
                # 统计每门课程的选课人数
                course_student_count = {}
                for course in result:
                    count = db.query(func.count(SelectCourse.course_user_id)).filter(
                        SelectCourse.course_id == course.course_id
                    ).scalar()
                    course_student_count[course.course_id] = count
                
                # 将 ORM 对象转换为字典列表
                courses_list = [
                    {
                        "course_id": course.course_id,
                        "course_name": course.course_name,
                        "teacher_id": course.teacher_id,
                        "teacher_name": course.teacher_name,
                        "course_info": course.course_info,
                        "start_time": course.start_time,
                        "end_time": course.end_time,
                        "week": ((datetime.strptime(course.end_time, "%Y-%m-%d") - datetime.strptime(course.start_time, "%Y-%m-%d")).days)//7,
                        "student_count": course_student_count.get(course.course_id, 0)
                    }
                    for course in result
                ]
                return {"code": "20000", "courses": courses_list}
        except Exception as e:
            logger.error(f"获取所有课程失败: {str(e)}")
            return {"code": "20003", "message": str(e)}

    @staticmethod
    def add_course(course_data: Course) -> dict:
        try:
            with get_db_session() as db:
                db.add(course_data)
                db.flush()
                return {
                    "code": "20000",
                    "message": "课程添加成功",
                    "course_id": course_data.course_id,
                }
        except IntegrityError as e:
            logger.error(f"课程重复: {str(e)}")
            return {"code": "20001", "message": str(e)}
        except SQLAlchemyError as e:
            logger.error(f"数据库错误: {str(e)}")
            return {"code": "20002", "message": str(e)}
        except Exception as e:
            logger.error(f"未知错误: {str(e)}")
            return {"code": "20003", "message": str(e)}

    @staticmethod
    def get_selected_courses_by_user(user_id: str) -> dict:
        """根据用户ID获取该用户的所有选课记录"""
        try:
            with get_db_session() as db:
                result = (
                    db.query(SelectCourse).filter(SelectCourse.user_id == user_id).all()
                )
                # 将 ORM 对象转换为字典列表
                select_courses_list = [
                    {
                        "course_user_id": select_course.course_user_id,
                        "course_id": select_course.course_id,
                        "user_id": select_course.user_id,
                        "bei1": select_course.bei1,
                        "bei2": select_course.bei2,
                        "bei3": select_course.bei3,
                        "bei4": select_course.bei4,
                        "bei5": select_course.bei5,
                    }
                    for select_course in result
                ]
                return {"code": "20000", "selected_courses": select_courses_list}
        except Exception as e:
            logger.error(f"获取用户选课记录失败: {str(e)}")
            return {"code": "20003", "message": str(e)}

    @staticmethod
    def add_select_course(course_id: str, user_id: str) -> dict:
        """添加选课记录"""
        try:
            with get_db_session() as db:
                # 拼接 course_user_id
                course_user_id = course_id + user_id

                # 检查是否已经选过该课程
                existing = (
                    db.query(SelectCourse)
                    .filter(SelectCourse.course_user_id == course_user_id)
                    .first()
                )
                if existing:
                    return {"code": "20001", "message": "该用户已选过此课程"}

                # 创建选课记录
                select_course = SelectCourse(
                    course_user_id=course_user_id, course_id=course_id, user_id=user_id
                )
                db.add(select_course)
                db.flush()
                return {
                    "code": "20000",
                    "message": "选课成功",
                    "course_user_id": course_user_id,
                }
        except IntegrityError as e:
            logger.error(f"选课记录重复: {str(e)}")
            return {"code": "20001", "message": "选课失败，记录已存在"}
        except SQLAlchemyError as e:
            logger.error(f"数据库错误: {str(e)}")
            return {"code": "20002", "message": str(e)}
        except Exception as e:
            logger.error(f"未知错误: {str(e)}")
            return {"code": "20003", "message": str(e)}

    @staticmethod
    def get_course_by_id(course_id: str) -> dict:
        """根据课程ID获取课程信息及选课人数"""
        try:
            with get_db_session() as db:
                
                course = db.query(Course).filter(Course.course_id == course_id).first()
                if course:
                    # 统计选课人数
                    student_count = db.query(func.count(SelectCourse.course_user_id)).filter(
                        SelectCourse.course_id == course_id
                    ).scalar()
                    
                    course_dict = {
                        "course_id": course.course_id,
                        "course_name": course.course_name,
                        "teacher_id": course.teacher_id,
                        "teacher_name": course.teacher_name,
                        "course_info": course.course_info,
                        "start_time": course.start_time,
                        "end_time": course.end_time,
                        "week": ((datetime.strptime(course.end_time, "%Y-%m-%d") - datetime.strptime(course.start_time, "%Y-%m-%d")).days)//7,
                        "student_count": student_count
                    }
                    return {"code": "20000", "course": course_dict}
                else:
                    return {"code": "20004", "message": "课程未找到"}
        except Exception as e:
            logger.error(f"获取课程信息失败: {str(e)}")
            return {"code": "20003", "message": str(e)}

    @staticmethod
    def get_select_course_group_by_course_id(course_id: CourseID) -> dict:
        """根据课程ID查询该课程的所有选课用户信息"""
        try:
            with get_db_session() as db:
                # 关联查询SelectCourse和User表,筛选指定课程
                results = (
                    db.query(SelectCourse, User)
                    .join(User, SelectCourse.user_id == User.user_id)
                    .filter(SelectCourse.course_id == course_id.course_id)
                    .all()
                )

                # 构建用户列表
                user_list = []
                for select_course, user in results:
                    user_list.append(
                        {
                            "user_id": user.user_id,
                            "user_name": user.user_name,
                            "user_email": user.user_email,
                        }
                    )

                return {
                    "code": "20000",
                    "course_id": course_id.course_id,
                    "user_list": user_list,
                    "total_students": len(user_list),
                }
        except Exception as e:
            logger.error(f"获取课程选课用户信息失败: {str(e)}")
            return {"code": "20003", "message": str(e)}

    @staticmethod
    def insert_course(course: InsertCourse) -> dict:
        """插入新课程"""
        try:
            with get_db_session() as db:
                # 将start_time字符串转换为datetime对象，支持多种格式
                start_time_str = course.start_time
                # 尝试解析带时间的格式
                try:
                    start_date = datetime.strptime(start_time_str, "%Y-%m-%d %H:%M:%S")
                except ValueError:
                    # 如果失败，尝试只解析日期
                    try:
                        start_date = datetime.strptime(start_time_str, "%Y-%m-%d")
                    except ValueError:
                        # 如果还是失败，尝试提取日期部分
                        start_date = datetime.strptime(
                            start_time_str.split()[0], "%Y-%m-%d"
                        )

                # 将week字符串转换为整数，计算结束日期
                weeks = int(course.week)
                end_date = start_date + timedelta(days=weeks * 7)
                # 将结束日期转换回字符串
                end_time_str = end_date.strftime("%Y-%m-%d")

                new_course = Course(
                    course_id=str(uuid.uuid4()),
                    course_name=course.course_name,
                    teacher_id=course.teacher_id,
                    teacher_name=course.teacher_name,
                    course_info=course.course_info,
                    start_time=course.start_time,
                    end_time=end_time_str,
                )
                db.add(new_course)
                db.flush()
                return {
                    "code": "20000",
                    "message": "课程插入成功",
                    "course_id": new_course.course_id,
                }
        except IntegrityError as e:
            logger.error(f"课程重复: {str(e)}")
            return {"code": "20001", "message": str(e)}
        except SQLAlchemyError as e:
            logger.error(f"数据库错误: {str(e)}")
            return {"code": "20002", "message": str(e)}
        except Exception as e:
            logger.error(f"未知错误: {str(e)}")
            return {"code": "20003", "message": str(e)}

    @staticmethod
    def delete_select_course_by_user_id(data: DeleteSelectCourseByUserID) -> dict:
        """删除用户的选课记录"""
        try:
            with get_db_session() as db:
                course_user_id = data.course_id + data.user_id
                record = (
                    db.query(SelectCourse)
                    .filter(SelectCourse.course_user_id == course_user_id)
                    .first()
                )
                if not record:
                    return {"code": "20004", "message": "未找到对应的选课记录"}

                db.delete(record)
                db.flush()
                return {"code": "20000", "message": "选课记录删除成功"}
        except SQLAlchemyError as e:
            logger.error(f"数据库错误: {str(e)}")
            return {"code": "20002", "message": str(e)}
        except Exception as e:
            logger.error(f"未知错误: {str(e)}")
            return {"code": "20003", "message": str(e)}

    @staticmethod
    def insert_many_stu_to_course(data: AddManyStuToCourse) -> dict:
        """批量添加学生选课记录"""
        try:
            with get_db_session() as db:
                added_count = 0
                for user_id in data.user_id_list:
                    course_user_id = data.course_id + user_id
                    # 检查是否已经选过该课程
                    existing = (
                        db.query(SelectCourse)
                        .filter(SelectCourse.course_user_id == course_user_id)
                        .first()
                    )
                    if existing:
                        continue  # 已存在则跳过

                    select_course = SelectCourse(
                        course_user_id=course_user_id,
                        course_id=data.course_id,
                        user_id=user_id,
                    )
                    db.add(select_course)
                    added_count += 1
                db.flush()
                return {"code": "20000", "message": f"成功添加{added_count}条选课记录"}
        except IntegrityError as e:
            logger.error(f"选课记录重复: {str(e)}")
            return {"code": "20001", "message": "选课失败，部分记录已存在"}
        except SQLAlchemyError as e:
            logger.error(f"数据库错误: {str(e)}")
            return {"code": "20002", "message": str(e)}
        except Exception as e:
            logger.error(f"未知错误: {str(e)}")
            return {"code": "20003", "message": str(e)}

    @staticmethod
    def delete_course_by_id(course_id: str) -> dict:
        """根据课程ID删除课程"""
        try:
            with get_db_session() as db:
                course = db.query(Course).filter(Course.course_id == course_id).first()
                if not course:
                    return {"code": "20004", "message": "未找到对应的课程"}

                db.delete(course)
                db.flush()
                return {"code": "20000", "message": "课程删除成功"}
        except SQLAlchemyError as e:
            logger.error(f"数据库错误: {str(e)}")
            return {"code": "20002", "message": str(e)}
        except Exception as e:
            logger.error(f"未知错误: {str(e)}")
            return {"code": "20003", "message": str(e)}

    @staticmethod
    def update_course_by_course_id(data: InsertCourse) -> dict:
        """根据课程ID更新课程信息"""
        try:
            with get_db_session() as db:
                course = (
                    db.query(Course).filter(Course.course_id == data.course_id).first()
                )
                if not course:
                    return {"code": "20004", "message": "未找到对应的课程"}

                    # 将start_time字符串转换为datetime对象，支持多种格式
                start_time_str = data.start_time
                # 尝试解析带时间的格式
                try:
                    start_date = datetime.strptime(start_time_str, "%Y-%m-%d %H:%M:%S")
                except ValueError:
                    # 如果失败，尝试只解析日期
                    try:
                        start_date = datetime.strptime(start_time_str, "%Y-%m-%d")
                    except ValueError:
                        # 如果还是失败，尝试提取日期部分
                        start_date = datetime.strptime(
                            start_time_str.split()[0], "%Y-%m-%d"
                        )
                # 将week字符串转换为整数，计算结束日期
                weeks = int(data.week)
                end_date = start_date + timedelta(days=weeks * 7)
                # 将结束日期转换回字符串
                end_time_str = end_date.strftime("%Y-%m-%d")

                # 更新课程信息
                course.course_name = data.course_name
                course.teacher_id = data.teacher_id
                course.teacher_name = data.teacher_name
                course.course_info = data.course_info
                course.start_time = data.start_time
                course.end_time = end_time_str

                db.flush()
                return {"code": "20000", "message": "课程信息更新成功"}
        except SQLAlchemyError as e:
            logger.error(f"数据库错误: {str(e)}")
            return {"code": "20002", "message": str(e)}
        except Exception as e:
            logger.error(f"未知错误: {str(e)}")
            return {"code": "20003", "message": str(e)}
    

    @staticmethod
    def select_course_by_teacher_id(teacher_id: UserID) -> dict:
        """根据教师ID获取该教师的所有课程信息及每门课的选课人数"""
        try:
            with get_db_session() as db:
                
                result = db.query(Course).filter(Course.teacher_id == teacher_id.user_id).all()
                
                # 统计每门课程的选课人数
                course_student_count = {}
                for course in result:
                    count = db.query(func.count(SelectCourse.course_user_id)).filter(
                        SelectCourse.course_id == course.course_id
                    ).scalar()
                    course_student_count[course.course_id] = count
                
                # 将 ORM 对象转换为字典列表
                courses_list = [
                    {
                        "course_id": course.course_id,
                        "course_name": course.course_name,
                        "teacher_id": course.teacher_id,
                        "teacher_name": course.teacher_name,
                        "course_info": course.course_info,
                        "start_time": course.start_time,
                        "end_time": course.end_time,
                        "week": ((datetime.strptime(course.end_time, "%Y-%m-%d") - datetime.strptime(course.start_time, "%Y-%m-%d")).days)//7,
                        "student_count": course_student_count.get(course.course_id, 0)
                    }
                    for course in result
                ]
                return {"code": "20000", "courses": courses_list}
        except Exception as e:
            logger.error(f"获取教师课程信息失败: {str(e)}")
            return {"code": "20003", "message": str(e)}
        
    @staticmethod
    def select_course_by_student_id(student_id: UserID) -> dict:
        """根据学生ID获取该学生的所有课程信息及每门课的选课人数"""
        try:
            with get_db_session() as db:
                
                # 先通过SelectCourse表获取该学生选的所有课程ID
                selected_courses = db.query(SelectCourse).filter(SelectCourse.user_id == student_id.user_id).all()
                course_ids = [sc.course_id for sc in selected_courses]
                
                # 再通过Course表获取对应的课程信息
                result = db.query(Course).filter(Course.course_id.in_(course_ids)).all()
                
                # 统计每门课程的选课人数
                course_student_count = {}
                for course_id in course_ids:
                    count = db.query(func.count(SelectCourse.course_user_id)).filter(
                        SelectCourse.course_id == course_id
                    ).scalar()
                    course_student_count[course_id] = count
                
                # 将 ORM 对象转换为字典列表
                courses_list = [
                    {
                        "course_id": course.course_id,
                        "course_name": course.course_name,
                        "teacher_id": course.teacher_id,
                        "teacher_name": course.teacher_name,
                        "course_info": course.course_info,
                        "start_time": course.start_time,
                        "end_time": course.end_time,
                        "week": ((datetime.strptime(course.end_time, "%Y-%m-%d") - datetime.strptime(course.start_time.split()[0], "%Y-%m-%d")).days) // 7,
                        "student_count": course_student_count.get(course.course_id, 0)
                    }
                    for course in result
                ]
                return {"code": "20000", "courses": courses_list}
        except Exception as e:
            logger.error(f"获取学生课程信息失败: {str(e)}")
            return {"code": "20003", "message": str(e)}