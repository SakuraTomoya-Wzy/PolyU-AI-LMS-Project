from sqlalchemy.exc import SQLAlchemyError, IntegrityError
from contextlib import contextmanager
from model.suvery_q import SuveryQ
from model.week import Week
from model.quiz_q import QuizQ
from model.course import Course
from model.course import SelectCourse
from schema.week import AddWeek, CourseID, DeleteAssignmentByCourseWeekUUID, FileName, InsertAssignmentToWeek, InsertMaterialToWeek, InsertQuizToWeek, InsertSurveyToWeek, SelectWeekByID, UpdateSurveryQList, WeekUpdateTitle
from schema.quiz_q import UpdateQuizQList
from database import SessionLocal
import logging
import uuid
from sqlalchemy.orm.attributes import flag_modified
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

class WeekDao:
    @staticmethod
    def add_week(addweek_data: AddWeek) -> dict:
        week_data=Week(**addweek_data.model_dump())
        try:
            with get_db_session() as db:
                db.add(week_data)
                db.flush()
                return {"code": "20000", "message": "周次信息添加成功", "course_week_id": week_data.course_week_id}
        except IntegrityError as e:
            logger.error(f"添加周次信息失败，数据完整性错误: {str(e)}")
            return {"code": "20001", "message": "数据完整性错误，可能存在重复的主键或违反唯一约束"}
        except SQLAlchemyError as e:
            logger.error(f"添加周次信息失败: {str(e)}")
            return {"code": "20002", "message": str(e)}
        
    @staticmethod
    def week_update_title(week_update_data: WeekUpdateTitle) -> dict:
        try:
            with get_db_session() as db:
                week_record = db.query(Week).filter(Week.course_week_id == week_update_data.course_week_id).first()
                if not week_record:
                    # 如果找不到记录，创建一个新记录
                    week_record = Week(
                        course_week_id=week_update_data.course_week_id,
                        course_id=week_update_data.course_id,
                        week_id=week_update_data.week_id,
                        title=week_update_data.title,
                        date=week_update_data.date,
                        materials=None,
                        assignments=None,
                        quizzes=None,
                        surveys=None,
                        bei1=None,
                        bei2=None,
                        bei3=None,
                        bei4=None,
                        bei5=None
                    )
                    db.add(week_record)
                else:
                    # 更新标题和日期
                    week_record.title = week_update_data.title
                    week_record.date = week_update_data.date
                db.flush()
                return {"code": "20000", "message": "周次信息更新成功"}
        except SQLAlchemyError as e:
            logger.error(f"更新周次信息失败: {str(e)}")
            return {"code": "20004", "message": str(e)}
        
    @staticmethod
    def get_week_by_course_id(course_id: str) -> dict:
        """根据课程ID获取周次信息"""
        try:
            with get_db_session() as db:
                week_records = db.query(Week).filter(Week.course_id == course_id).all()
                if week_records:
                    weeks_list = []
                    for week in week_records:
                        week_dict = {
                            "course_week_id": week.course_week_id,
                            "course_id": week.course_id,
                            "week_id": week.week_id,
                            "title": week.title,
                            "date": week.date,
                            "materials": week.materials,
                            "assignments": week.assignments,
                            "quizzes": week.quizzes,
                            "surveys": week.surveys,
                            "bei1": week.bei1,
                            "bei2": week.bei2,
                            "bei3": week.bei3,
                            "bei4": week.bei4,
                            "bei5": week.bei5,
                        }
                        weeks_list.append(week_dict)
                    return {"code": "20000", "weeks": weeks_list}
                else:
                    return {"code": "20004", "message": "未找到该课程的周次信息"}
        except SQLAlchemyError as e:
            logger.error(f"获取周次信息失败: {str(e)}")
            return {"code": "20005", "message": str(e)}
        
    @staticmethod
    def update_materials(course_week_id: str, material: dict) -> dict:
        """向周次的教学材料数组中添加一个材料对象"""
        try:
            with get_db_session() as db:
                week_record = db.query(Week).filter(Week.course_week_id == course_week_id).first()
                if not week_record:
                    return {"code": "20006", "message": "未找到该周次信息"}
                
                # 如果 materials 为空，初始化为空列表
                if week_record.materials is None:
                    week_record.materials = []
                
                # 在数组中添加新的材料对象
                week_record.materials.append(material)
                
                # 标记字段已修改（JSONB 字段需要这样做）
                from sqlalchemy.orm.attributes import flag_modified
                flag_modified(week_record, 'materials')
                
                db.flush()
                return {"code": "20000", "message": "教学材料添加成功"}
        except SQLAlchemyError as e:
            logger.error(f"添加教学材料失败: {str(e)}")
            return {"code": "20007", "message": str(e)}
        
    @staticmethod
    def update_assignments(course_week_id: str, assignment: dict) -> dict:
        """向周次的作业数组中添加一个作业对象"""
        try:
            with get_db_session() as db:
                week_record = db.query(Week).filter(Week.course_week_id == course_week_id).first()
                if not week_record:
                    return {"code": "20008", "message": "未找到该周次信息"}
                
                # 如果 assignments 为空，初始化为空列表
                if week_record.assignments is None:
                    week_record.assignments = []
                
                # 在数组中添加新的作业对象
                week_record.assignments.append(assignment)
                
                # 标记字段已修改（JSONB 字段需要这样做）
                from sqlalchemy.orm.attributes import flag_modified
                flag_modified(week_record, 'assignments')
                
                db.flush()
                return {"code": "20000", "message": "作业添加成功"}
        except SQLAlchemyError as e:
            logger.error(f"添加作业失败: {str(e)}")
            return {"code": "20009", "message": str(e)}
        
    @staticmethod
    def update_quizzes(course_week_id: str, quiz: dict) -> dict:
        """向周次的测验数组中添加一个测验对象"""
        try:
            with get_db_session() as db:
                week_record = db.query(Week).filter(Week.course_week_id == course_week_id).first()
                if not week_record:
                    return {"code": "20010", "message": "未找到该周次信息"}
                
                # 如果 quizzes 为空，初始化为空列表
                if week_record.quizzes is None:
                    week_record.quizzes = []
                
                # 在数组中添加新的测验对象
                week_record.quizzes.append(quiz)
                
                # 标记字段已修改（JSONB 字段需要这样做）
                from sqlalchemy.orm.attributes import flag_modified
                flag_modified(week_record, 'quizzes')
                
                db.flush()
                return {"code": "20000", "message": "测验添加成功"}
        except SQLAlchemyError as e:
            logger.error(f"添加测验失败: {str(e)}")
            return {"code": "20011", "message": str(e)}
        
    @staticmethod
    def update_surveys(course_week_id: str, survey: dict) -> dict:
        """向周次的调查问卷数组中添加一个调查问卷对象"""
        try:
            with get_db_session() as db:
                week_record = db.query(Week).filter(Week.course_week_id == course_week_id).first()
                if not week_record:
                    return {"code": "20012", "message": "未找到该周次信息"}
                
                # 如果 surveys 为空，初始化为空列表
                if week_record.surveys is None:
                    week_record.surveys = []
                
                # 在数组中添加新的调查问卷对象
                week_record.surveys.append(survey)
                
                # 标记字段已修改（JSONB 字段需要这样做）
                from sqlalchemy.orm.attributes import flag_modified
                flag_modified(week_record, 'surveys')
                
                db.flush()
                return {"code": "20000", "message": "调查问卷添加成功"}
        except SQLAlchemyError as e:
            logger.error(f"添加调查问卷失败: {str(e)}")
            return {"code": "20013", "message": str(e)}
        
    @staticmethod
    def get_all_materials() -> dict:
        """获取所有周次的教学材料"""
        try:
            with get_db_session() as db:
                week_records = db.query(Week).all()
                all_materials = []
                for week in week_records:
                    if week.materials and isinstance(week.materials, list):
                        all_materials.extend(week.materials)
                return {"code": "20000", "materials": all_materials}
        except SQLAlchemyError as e:
            logger.error(f"获取所有教学材料失败: {str(e)}")
            return {"code": "20014", "message": str(e)}
        
    @staticmethod
    def get_all_assignments() -> dict:
        """获取所有周次的作业"""
        try:
            with get_db_session() as db:
                week_records = db.query(Week).all()
                all_assignments = []
                for week in week_records:
                    if week.assignments and isinstance(week.assignments, list):
                        all_assignments.extend(week.assignments)
                return {"code": "20000", "assignments": all_assignments}
        except SQLAlchemyError as e:
            logger.error(f"获取所有作业失败: {str(e)}")
            return {"code": "20015", "message": str(e)}
        
    @staticmethod
    def update_assignment(assignment: dict) -> dict:
        """遍历所有 week 记录，更新 assignments 数组中指定 id 的作业对象"""
        try:
            with get_db_session() as db:
                # 获取作业 ID
                assignment_id = assignment.get("id")
                if not assignment_id:
                    return {"code": "20018", "message": "作业对象必须包含 id 字段"}
                
                # 获取所有 week 记录
                week_records = db.query(Week).all()
                
                updated = False
                for week_record in week_records:
                    # 检查该 week 是否有 assignments
                    if week_record.assignments is None or not isinstance(week_record.assignments, list):
                        continue
                    
                    # 在该 week 的 assignments 中查找匹配的作业
                    for i, existing_assignment in enumerate(week_record.assignments):
                        if existing_assignment.get("id") == assignment_id:
                            # 找到匹配的作业，更新它
                            week_record.assignments[i] = assignment
                            flag_modified(week_record, 'assignments')
                            updated = True
                            break
                    
                    # 如果已经找到并更新，跳出外层循环
                    if updated:
                        break
                
                if not updated:
                    return {"code": "20019", "message": f"未找到 id 为 {assignment_id} 的作业"}
                
                db.flush()
                return {"code": "20000", "message": "作业更新成功"}
        except SQLAlchemyError as e:
            logger.error(f"更新作业失败: {str(e)}")
            return {"code": "20020", "message": str(e)}
        
    @staticmethod
    def select_all_quizzes() -> dict:
        """获取所有周次的测验，包含 week 的 course_id 和 course_name 信息"""
        try:
            with get_db_session() as db:
                week_records = db.query(Week).all()
                all_quizzes = []
                
                # 预先获取所有课程信息，避免多次查询
                courses = {course.course_id: course.course_name for course in db.query(Course).all()}
                
                for week in week_records:
                    if week.quizzes and isinstance(week.quizzes, list):
                        # 为每个 quiz 添加 course_id 和 course_name 字段
                        for quiz in week.quizzes:
                            quiz_with_info = quiz.copy() if isinstance(quiz, dict) else quiz
                            if isinstance(quiz_with_info, dict):
                                quiz_with_info["course_id"] = week.course_id
                                # 从预加载的字典中获取 course_name
                                quiz_with_info["course_name"] = courses.get(week.course_id, "未知课程")
                            all_quizzes.append(quiz_with_info)
                return {"code": "20000", "quizzes": all_quizzes}
        except SQLAlchemyError as e:
            logger.error(f"获取所有测验失败: {str(e)}")
            return {"code": "20016", "message": str(e)}
        
    @staticmethod
    def update_quiz_q(quiz_list: UpdateQuizQList) -> dict:
        """批量添加或更新测验信息到 quiz_q 表,并更新 week 表中对应的测验总分"""
        try:
            with get_db_session() as db:
                updated_count = 0
                created_count = 0
                
                # 第一步: 按 quiz_id 分组统计 q_score 总和
                quiz_score_dict = {}
                for quiz_data in quiz_list.quizzes:
                    quiz_id = quiz_data.quiz_id
                    # 确保 q_score 是数字类型
                    try:
                        q_score = float(quiz_data.q_score) if quiz_data.q_score else 0
                    except (ValueError, TypeError):
                        q_score = 0
                    
                    if quiz_id not in quiz_score_dict:
                        quiz_score_dict[quiz_id] = 0
                    quiz_score_dict[quiz_id] += q_score
                
                logger.info(f"统计得到的测验总分: {quiz_score_dict}")
                
                # 第二步: 添加或更新 quiz_q 表记录
                for quiz_data in quiz_list.quizzes:
                    # 查找是否已存在该 uuid 的记录
                    existing_quiz = db.query(QuizQ).filter(QuizQ.uuid == quiz_data.uuid).first()
                    
                    # 使用统计后的 quiz_score
                    calculated_quiz_score = quiz_score_dict.get(quiz_data.quiz_id, 0)
                    
                    if existing_quiz:
                        # 存在则更新
                        existing_quiz.quiz_id = quiz_data.quiz_id
                        existing_quiz.quiz_name = quiz_data.quiz_name
                        existing_quiz.quiz_time = quiz_data.quiz_time
                        existing_quiz.quiz_score = calculated_quiz_score
                        existing_quiz.quiz_status = quiz_data.quiz_status
                        existing_quiz.quiz_question_number = quiz_data.quiz_question_number
                        existing_quiz.q_question = quiz_data.q_question
                        existing_quiz.q_options = quiz_data.q_options
                        existing_quiz.q_correct_answer = quiz_data.q_correct_answer
                        existing_quiz.q_type = quiz_data.q_type
                        existing_quiz.q_score = quiz_data.q_score
                        updated_count += 1
                        logger.info(f"更新测验记录: {quiz_data.uuid}, quiz_score={calculated_quiz_score}")
                    else:
                        # 不存在则创建
                        new_quiz = QuizQ(
                            uuid=str(uuid.uuid4()),
                            quiz_id=quiz_data.quiz_id,
                            quiz_name=quiz_data.quiz_name,
                            quiz_time=quiz_data.quiz_time,
                            quiz_score=calculated_quiz_score,
                            quiz_status=quiz_data.quiz_status,
                            quiz_question_number=quiz_data.quiz_question_number,
                            q_question=quiz_data.q_question,
                            q_options=quiz_data.q_options,
                            q_correct_answer=quiz_data.q_correct_answer,
                            q_type=quiz_data.q_type,
                            q_score=quiz_data.q_score
                        )
                        db.add(new_quiz)
                        created_count += 1
                        logger.info(f"创建测验记录: {quiz_data.uuid}, quiz_score={calculated_quiz_score}")
                
                # 第三步: 更新 week 表中 quizzes 数组里的测验总分
                week_records = db.query(Week).all()
                week_updated_count = 0
                
                for week_record in week_records:
                    if week_record.quizzes and isinstance(week_record.quizzes, list):
                        modified = False
                        for quiz in week_record.quizzes:
                            if isinstance(quiz, dict) and quiz.get("id") in quiz_score_dict:
                                # 更新该测验的 score 字段
                                quiz["score"] = quiz_score_dict[quiz["id"]]
                                modified = True
                                logger.info(f"更新 week {week_record.course_week_id} 中 quiz {quiz['id']} 的总分为 {quiz['score']}")
                        
                        if modified:
                            flag_modified(week_record, 'quizzes')
                            week_updated_count += 1
                
                db.flush()
                return {
                    "code": "20000",
                    "message": f"成功处理 {created_count + updated_count} 条测验记录, 更新了 {week_updated_count} 个周次的测验总分",
                    "created": created_count,
                    "updated": updated_count,
                    "week_updated": week_updated_count
                }
        except SQLAlchemyError as e:
            logger.error(f"批量更新测验失败: {str(e)}")
            return {"code": "20017", "message": str(e)}
    
    @staticmethod
    def select_quiz_by_id(quiz_id: str) -> dict:
        """根据 quiz_id 获取测验信息"""
        try:
            with get_db_session() as db:
                quiz_records = db.query(QuizQ).filter(QuizQ.quiz_id == quiz_id).all()
                if quiz_records:
                    quizzes_list = []
                    for quiz in quiz_records:
                        quiz_dict = {
                            "uuid": quiz.uuid,
                            "quiz_id": quiz.quiz_id,
                            "quiz_name": quiz.quiz_name,
                            "quiz_time": quiz.quiz_time,
                            "quiz_score": quiz.quiz_score,
                            "quiz_status": quiz.quiz_status,
                            "quiz_question_number": quiz.quiz_question_number,
                            "q_question": quiz.q_question,
                            "q_options": quiz.q_options,
                            "q_correct_answer": quiz.q_correct_answer,
                            "q_type": quiz.q_type,
                            "q_score": quiz.q_score
                        }
                        quizzes_list.append(quiz_dict)
                    return {"code": "20000", "quizzes": quizzes_list}
                else:
                    return {"code": "20004", "message": "未找到该测验信息"}
        except SQLAlchemyError as e:
            logger.error(f"获取测验信息失败: {str(e)}")
            return {"code": "20005", "message": str(e)}

    @staticmethod
    def get_all_suverys() -> dict:
        """获取所有周次的调查问卷，包含 course_id、course_name 和 teacher_name 信息"""
        try:
            with get_db_session() as db:
                week_records = db.query(Week).all()
                all_surveys = []
                
                # 预先获取所有课程信息，避免多次查询
                courses = {course.course_id: {
                    "course_name": course.course_name,
                    "teacher_name": course.teacher_name
                } for course in db.query(Course).all()}
                
                for week in week_records:
                    if week.surveys and isinstance(week.surveys, list):
                        # 为每个 survey 添加 course_id、course_name 和 teacher_name 字段
                        for survey in week.surveys:
                            survey_with_info = survey.copy() if isinstance(survey, dict) else survey
                            if isinstance(survey_with_info, dict):
                                survey_with_info["course_id"] = week.course_id
                                course_info = courses.get(week.course_id, {})
                                survey_with_info["course_name"] = course_info.get("course_name", "未知课程")
                                survey_with_info["teacher_name"] = course_info.get("teacher_name", "未知教师")
                            all_surveys.append(survey_with_info)
                return {"code": "20000", "surveys": all_surveys}
        except SQLAlchemyError as e:
            logger.error(f"获取所有调查问卷失败: {str(e)}")
            return {"code": "20017", "message": str(e)}

    @staticmethod
    def update_survey_by_id(survey: dict) -> dict:
        """遍历所有 week 记录，更新 surveys 数组中指定 id 的调查问卷对象，只更新传入的字段"""
        try:
            with get_db_session() as db:
                # 获取调查问卷 ID
                survey_id = survey.get("id")
                if not survey_id:
                    return {"code": "20018", "message": "调查问卷对象必须包含 id 字段"}
                
                # 获取所有 week 记录
                week_records = db.query(Week).all()
                
                updated = False
                for week_record in week_records:
                    # 检查该 week 是否有 surveys
                    if week_record.surveys is None or not isinstance(week_record.surveys, list):
                        continue
                    
                    # 在该 week 的 surveys 中查找匹配的调查问卷
                    for i, existing_survey in enumerate(week_record.surveys):
                        if existing_survey.get("id") == survey_id:
                            # 找到匹配的调查问卷，只更新传入的字段
                            for key, value in survey.items():
                                existing_survey[key] = value
                            
                            week_record.surveys[i] = existing_survey
                            flag_modified(week_record, 'surveys')
                            updated = True
                            break
                    
                    # 如果已经找到并更新，跳出外层循环
                    if updated:
                        break
                
                if not updated:
                    return {"code": "20019", "message": f"未找到 id 为 {survey_id} 的调查问卷"}
                
                db.flush()
                return {"code": "20000", "message": "调查问卷更新成功"}
        except SQLAlchemyError as e:
            logger.error(f"更新调查问卷失败: {str(e)}")
            return {"code": "20020", "message": str(e)}

    @staticmethod
    def get_suvery_q_by_suvery_id(survey_id: str) -> dict:
        """根据 survey_id 获取调查问卷信息"""
        try:
            with get_db_session() as db:
                suvery_records = db.query(SuveryQ).filter(SuveryQ.suvery_id == survey_id).all()
                if suvery_records:
                    suverys_list = []
                    for suvery in suvery_records:
                        suvery_dict = {
                            "uuid": suvery.uuid,
                            "suvery_id": suvery.suvery_id,
                            "suvery_name": suvery.suvery_name,
                            "suvery_time": suvery.suvery_time,
                            "suvery_score": suvery.suvery_score,
                            "suvery_status": suvery.suvery_status,
                            "suvery_question_number": suvery.suvery_question_number,
                            "q_question": suvery.q_question,
                            "q_options": suvery.q_options,
                            "q_correct_answer": suvery.q_correct_answer
                        }
                        suverys_list.append(suvery_dict)
                    return {"code": "20000", "suverys": suverys_list}
                else:
                    return {"code": "20004", "message": "未找到该调查问卷信息"}
        except SQLAlchemyError as e:
            logger.error(f"获取调查问卷信息失败: {str(e)}")
            return {"code": "20005", "message": str(e)}
    
    @staticmethod
    def add_suvery_q(suvery_data: UpdateSurveryQList) -> dict:
        """批量添加或更新调查问卷信息到 suvery_q 表,并更新 week 表中对应的调查问卷基本信息"""
        try:
            with get_db_session() as db:
                updated_count = 0
                created_count = 0
                
                # 第一步: 添加或更新 suvery_q 表记录
                for survey_q in suvery_data.suverys:
                    # 查找是否已存在该 uuid 的记录
                    existing_survey = db.query(SuveryQ).filter(SuveryQ.uuid == survey_q.uuid).first()
                    
                    if existing_survey:
                        # 存在则更新
                        existing_survey.suvery_id = survey_q.suvery_id
                        existing_survey.suvery_name = survey_q.suvery_name
                        existing_survey.suvery_time = survey_q.suvery_time
                        existing_survey.suvery_score = survey_q.suvery_score
                        existing_survey.suvery_status = survey_q.suvery_status
                        existing_survey.suvery_question_number = survey_q.suvery_question_number
                        existing_survey.q_question = survey_q.q_question
                        existing_survey.q_options = survey_q.q_options
                        existing_survey.q_correct_answer = survey_q.q_correct_answer
                        existing_survey.q_type = survey_q.q_type
                        existing_survey.q_score = survey_q.q_score
                        updated_count += 1
                        logger.info(f"更新调查问卷记录: {survey_q.uuid}")
                    else:
                        # 不存在则创建新的 uuid
                        new_survey = SuveryQ(
                            uuid=str(uuid.uuid4()),
                            suvery_id=survey_q.suvery_id,
                            suvery_name=survey_q.suvery_name,
                            suvery_time=survey_q.suvery_time,
                            suvery_score=survey_q.suvery_score,
                            suvery_status=survey_q.suvery_status,
                            suvery_question_number=survey_q.suvery_question_number,
                            q_question=survey_q.q_question,
                            q_options=survey_q.q_options,
                            q_correct_answer=survey_q.q_correct_answer,
                            q_type=survey_q.q_type,
                            q_score=survey_q.q_score
                        )
                        db.add(new_survey)
                        created_count += 1
                        logger.info(f"创建调查问卷记录: {new_survey.uuid}")
                
                # 第二步: 更新 week 表中 surveys 数组里的调查问卷基本信息
                week_records = db.query(Week).all()
                week_updated_count = 0
                
                # 构建更新数据对象（只包含 id 到 teacher_name 的字段）
                update_data = {
                    "id": suvery_data.id,
                    "name": suvery_data.name,
                    "course": suvery_data.course,
                    "description": suvery_data.description,
                    "course_id": suvery_data.course_id,
                    "course_name": suvery_data.course_name,
                    "teacher_name": suvery_data.teacher_name
                }
                
                for week_record in week_records:
                    if week_record.surveys and isinstance(week_record.surveys, list):
                        modified = False
                        for survey in week_record.surveys:
                            if isinstance(survey, dict) and survey.get("id") == suvery_data.id:
                                # 只更新指定的字段，保留其他字段不变
                                for key, value in update_data.items():
                                    survey[key] = value
                                modified = True
                                logger.info(f"更新 week {week_record.course_week_id} 中 survey {suvery_data.id} 的基本信息")
                        
                        if modified:
                            flag_modified(week_record, 'surveys')
                            week_updated_count += 1
                
                db.flush()
                return {
                    "code": "20000",
                    "message": f"成功处理 {created_count + updated_count} 条调查问卷记录, 更新了 {week_updated_count} 个周次的调查问卷信息",
                    "created": created_count,
                    "updated": updated_count,
                    "week_updated": week_updated_count
                }
        except SQLAlchemyError as e:
            logger.error(f"批量更新调查问卷失败: {str(e)}")
            return {"code": "20021", "message": str(e)}

    @staticmethod
    def delete_survey_q_by_survey_id(survey_id: str) -> dict:
        """根据 survey_id 删除 suvery_q 表中的调查问卷记录"""
        try:
            with get_db_session() as db:
                deleted_count = db.query(SuveryQ).filter(SuveryQ.suvery_id == survey_id).delete()
                if deleted_count > 0:
                    return {"code": "20000", "message": f"成功删除 {deleted_count} 条调查问卷记录"}
                else:
                    return {"code": "20022", "message": "未找到对应的调查问卷记录进行删除"}
        except SQLAlchemyError as e:
            logger.error(f"删除调查问卷记录失败: {str(e)}")
            return {"code": "20023", "message": str(e)}

    @staticmethod
    def count_num_of_q_by_survey() -> dict:
        """统计 suvery_q 表中每个 survey_id 对应的问题数量"""
        try:
            with get_db_session() as db:
                from sqlalchemy import func
                results = db.query(
                    SuveryQ.suvery_id,
                    func.count(SuveryQ.uuid).label('question_count')
                ).group_by(SuveryQ.suvery_id).all()
                
                survey_counts = {survey_id: count for survey_id, count in results}
                
                return {"code": "20000", "survey_question_counts": survey_counts}
        except SQLAlchemyError as e:
            logger.error(f"统计调查问卷问题数量失败: {str(e)}")
            return {"code": "20024", "message": str(e)}

    @staticmethod
    def insert_material_to_week(data: InsertMaterialToWeek) -> dict:
        """向指定周次插入教学材料，如果周次不存在则创建"""
        course_week_id: str = data.course_id+"_"+data.week_id
        try:
            with get_db_session() as db:
                week_record = db.query(Week).filter(Week.course_week_id == course_week_id).first()
                
                if not week_record:
                    # 如果周次记录不存在，创建新记录
                    # data.material 如果是列表，展开添加；如果是单个对象，作为列表添加
                    if isinstance(data.material, list):
                        materials_to_add = data.material
                    else:
                        materials_to_add = [data.material]
                    
                    week_record = Week(
                        course_week_id=course_week_id,
                        course_id=data.course_id,
                        week_id=data.week_id,
                        week_title=data.week_title,
                        materials=materials_to_add,
                    )
                    db.add(week_record)
                    logger.info(f"创建新周次记录: {course_week_id}")
                else:
                    # 如果周次记录存在，更新 materials 字段
                    if week_record.materials is None:
                        week_record.materials = []
                    
                    # 如果 data.material 是列表，展开添加每个元素；否则添加单个对象
                    if isinstance(data.material, list):
                        week_record.materials.extend(data.material)
                    else:
                        week_record.materials.append(data.material)
                    
                    # 标记字段已修改（JSONB 字段需要这样做）
                    flag_modified(week_record, 'materials')
                    logger.info(f"更新周次记录的材料: {course_week_id}")
                
                db.flush()
                return {"code": "20000", "message": "教学材料添加成功"}
        except SQLAlchemyError as e:
            logger.error(f"添加教学材料失败: {str(e)}")
            return {"code": "20026", "message": str(e)}

    @staticmethod
    def insert_assignment_to_week(data: InsertAssignmentToWeek) -> dict:
        """向指定周次插入作业，如果周次不存在则创建"""
        course_week_id: str = data.course_id+"_"+data.week_id
        try:
            with get_db_session() as db:
                week_record = db.query(Week).filter(Week.course_week_id == course_week_id).first()
                
                if not week_record:
                    # 如果周次记录不存在，创建新记录
                    # data.assignment 如果是列表，展开添加；如果是单个对象，作为列表添加
                    if isinstance(data.assignment, list):
                        assignments_to_add = data.assignment
                    else:
                        assignments_to_add = [data.assignment]
                    
                    week_record = Week(
                        course_week_id=course_week_id,
                        course_id=data.course_id,
                        week_id=data.week_id,
                        week_title=data.week_title,
                        assignments=assignments_to_add,
                    )
                    db.add(week_record)
                    logger.info(f"创建新周次记录: {course_week_id}")
                else:
                    # 如果周次记录存在，更新 assignments 字段
                    if week_record.assignments is None:
                        week_record.assignments = []
                    
                    # 如果 data.assignment 是列表，展开添加每个元素；否则添加单个对象
                    if isinstance(data.assignment, list):
                        week_record.assignments.extend(data.assignment)
                    else:
                        week_record.assignments.append(data.assignment)
                    
                    # 标记字段已修改（JSONB 字段需要这样做）
                    flag_modified(week_record, 'assignments')
                    logger.info(f"更新周次记录的作业: {course_week_id}")
                
                db.flush()
                return {"code": "20000", "message": "作业添加成功"}
        except SQLAlchemyError as e:
            logger.error(f"添加作业失败: {str(e)}")
            return {"code": "20027", "message": str(e)}
        
    @staticmethod
    def insert_quiz_to_week(data: InsertQuizToWeek) -> dict:
        """向指定周次插入测验，如果周次不存在则创建"""
        course_week_id: str = data.course_id+"_"+data.week_id
        try:
            with get_db_session() as db:
                week_record = db.query(Week).filter(Week.course_week_id == course_week_id).first()
                
                if not week_record:
                    # 如果周次记录不存在，创建新记录
                    # data.quiz 如果是列表，展开添加；如果是单个对象，作为列表添加
                    if isinstance(data.quiz, list):
                        quizzes_to_add = data.quiz
                    else:
                        quizzes_to_add = [data.quiz]
                    
                    week_record = Week(
                        course_week_id=course_week_id,
                        course_id=data.course_id,
                        week_id=data.week_id,
                        week_title=data.week_title,
                        quizzes=quizzes_to_add,
                    )
                    db.add(week_record)
                    logger.info(f"创建新周次记录: {course_week_id}")
                else:
                    # 如果周次记录存在，更新 quizzes 字段
                    if week_record.quizzes is None:
                        week_record.quizzes = []
                    
                    # 如果 data.quiz 是列表，展开添加每个元素；否则添加单个对象
                    if isinstance(data.quiz, list):
                        week_record.quizzes.extend(data.quiz)
                    else:
                        week_record.quizzes.append(data.quiz)
                    
                    # 标记字段已修改（JSONB 字段需要这样做）
                    flag_modified(week_record, 'quizzes')
                    logger.info(f"更新周次记录的测验: {course_week_id}")
                
                db.flush()
                return {"code": "20000", "message": "测验添加成功"}
        except SQLAlchemyError as e:
            logger.error(f"添加测验失败: {str(e)}")
            return {"code": "20028", "message": str(e)}
    
    @staticmethod
    def insert_survey_to_week(data: InsertSurveyToWeek) -> dict:
        """向指定周次插入调查问卷，如果周次不存在则创建"""
        course_week_id: str = data.course_id+"_"+data.week_id
        try:
            with get_db_session() as db:
                week_record = db.query(Week).filter(Week.course_week_id == course_week_id).first()
                
                if not week_record:
                    # 如果周次记录不存在，创建新记录
                    # data.survey 如果是列表，展开添加；如果是单个对象，作为列表添加
                    if isinstance(data.survey, list):
                        surveys_to_add = data.survey
                    else:
                        surveys_to_add = [data.survey]
                    
                    week_record = Week(
                        course_week_id=course_week_id,
                        course_id=data.course_id,
                        week_id=data.week_id,
                        week_title=data.week_title,
                        surveys=surveys_to_add,
                    )
                    db.add(week_record)
                    logger.info(f"创建新周次记录: {course_week_id}")
                else:
                    # 如果周次记录存在，更新 surveys 字段
                    if week_record.surveys is None:
                        week_record.surveys = []
                    
                    # 如果 data.survey 是列表，展开添加每个元素；否则添加单个对象
                    if isinstance(data.survey, list):
                        week_record.surveys.extend(data.survey)
                    else:
                        week_record.surveys.append(data.survey)
                    
                    # 标记字段已修改（JSONB 字段需要这样做）
                    flag_modified(week_record, 'surveys')
                    logger.info(f"更新周次记录的调查问卷: {course_week_id}")
                
                db.flush()
                return {"code": "20000", "message": "调查问卷添加成功"}
        except SQLAlchemyError as e:
            logger.error(f"添加调查问卷失败: {str(e)}")
            return {"code": "20029", "message": str(e)}

    @staticmethod
    def select_materials_by_course_id(data: CourseID) -> dict:
        """根据 course_id 获取教学材料，汇总到week级别，并且把course的信息带出来"""
        try:
            with get_db_session() as db:
                # 查询课程信息
                course = db.query(Course).filter(Course.course_id == data.course_id).first()
                if not course:
                    return {"code": "20030", "message": "未找到该课程信息"}
                
                # 查询该课程的所有周次记录
                week_records = db.query(Week).filter(Week.course_id == data.course_id).order_by(Week.week_id).all()
                
                # 汇总材料到 week 级别
                weeks_materials = []
                for week in week_records:
                    week_data = {
                        "course_week_id": week.course_week_id,
                        "week_id": week.week_id,
                        "week_title": week.week_title,
                        "materials": week.materials if week.materials else []
                    }
                    weeks_materials.append(week_data)
                
                # 构建返回结果，包含课程信息
                result = {
                    "code": "20000",
                    "course_info": {
                        "course_id": course.course_id,
                        "course_name": course.course_name,
                        "teacher_id": course.teacher_id,
                        "teacher_name": course.teacher_name,
                        "course_info": course.course_info,
                        "start_time": course.start_time,
                        "end_time": course.end_time
                    },
                    "weeks": weeks_materials
                }
                
                return result
        except SQLAlchemyError as e:
            logger.error(f"获取课程教学材料失败: {str(e)}")
            return {"code": "20031", "message": str(e)}
        
    @staticmethod
    def delete_material_from_week(data: FileName) -> dict:
        """从指定周次删除教学材料,与传入url相等的材料"""
        course_week_id: str = data.course_id+"_"+data.week_id
        try:
            with get_db_session() as db:
                week_record = db.query(Week).filter(Week.course_week_id == course_week_id).first()
                if not week_record:
                    return {"code": "20032", "message": "未找到该周次信息"}
                
                if week_record.materials is None or not isinstance(week_record.materials, list):
                    return {"code": "20033", "message": "该周次没有教学材料可删除"}
                
                # 过滤掉要删除的材料（单层列表结构）
                original_count = len(week_record.materials)
                week_record.materials = [
                    material for material in week_record.materials
                    if not (isinstance(material, dict) and material.get("url") == data.url)
                ]
                
                if len(week_record.materials) == original_count:
                    return {"code": "20034", "message": "未找到指定的教学材料进行删除"}
                
                # 标记字段已修改（JSONB 字段需要这样做）
                flag_modified(week_record, 'materials')
                
                db.flush()
                return {"code": "20000", "message": "教学材料删除成功"}
        except SQLAlchemyError as e:
            logger.error(f"删除教学材料失败: {str(e)}")
            return {"code": "20035", "message": str(e)}

    @staticmethod
    def update_assignment_to_week(data: InsertAssignmentToWeek) -> dict:
        """向相同course_id,week_id下更新作业，将assignments数组中uuid相同的作业进行更新"""
        course_week_id: str = data.course_id+"_"+data.week_id
        try:
            with get_db_session() as db:
                week_record = db.query(Week).filter(Week.course_week_id == course_week_id).first()
                
                if not week_record:
                    return {"code": "20036", "message": "未找到该周次信息"}
                
                if week_record.assignments is None or not isinstance(week_record.assignments, list):
                    return {"code": "20037", "message": "该周次没有作业可更新"}
                
                # 查找并更新匹配的作业（根据 uuid 字段）
                # assignments 结构: [[{}, {}], [{}, {}]] - 双层嵌套列表
                # data.assignment 是一个列表 [{...}]，从中提取第一个元素的 uuid
                updated = False
                
                if not isinstance(data.assignment, list) or len(data.assignment) == 0:
                    return {"code": "20037", "message": "传入的作业数据格式错误"}
                
                # 从传入的作业列表中获取第一个作业的 uuid
                target_assignment = data.assignment[0] if isinstance(data.assignment[0], dict) else None
                if not target_assignment:
                    return {"code": "20037", "message": "传入的作业数据格式错误"}
                
                target_uuid = target_assignment.get("uuid")
                
                for i, assignment_group in enumerate(week_record.assignments):
                    if isinstance(assignment_group, list):
                        # 遍历列表中的每个作业字典
                        for j, existing_assignment in enumerate(assignment_group):
                            if isinstance(existing_assignment, dict) and existing_assignment.get("uuid") == target_uuid:
                                # 找到匹配的作业，更新它
                                week_record.assignments[i][j] = target_assignment
                                flag_modified(week_record, 'assignments')
                                updated = True
                                logger.info(f"更新作业成功: uuid={target_uuid}, 位置=[{i}][{j}]")
                                break
                    elif isinstance(assignment_group, dict):
                        # 兼容直接是字典的情况
                        if assignment_group.get("uuid") == target_uuid:
                            week_record.assignments[i] = target_assignment
                            flag_modified(week_record, 'assignments')
                            updated = True
                            logger.info(f"更新作业成功: uuid={target_uuid}, 位置=[{i}]")
                            break
                    
                    if updated:
                        break
                
                if not updated:
                    logger.warning(f"未找到指定的作业进行更新: uuid={target_uuid}")
                    return {"code": "20038", "message": "未找到指定的作业进行更新"}
                
                db.flush()
                return {"code": "20000", "message": "作业更新成功"}
        except SQLAlchemyError as e:
            logger.error(f"更新作业失败: {str(e)}")
            return {"code": "20039", "message": str(e)}

    @staticmethod
    def select_assignment_by_teacher_id(teacher_id: str) -> dict:
        """根据 teacher_id 获取该教师所授课程的所有作业信息，包含 course_id、course_name 和 teacher_name 信息"""
        try:
            with get_db_session() as db:
                # 先获取该教师所授课程的 course_id 列表
                courses = db.query(Course).filter(Course.teacher_id == teacher_id).all()
                course_ids = [course.course_id for course in courses]
                
                if not course_ids:
                    return {"code": "20040", "message": "该教师未授课或课程信息不存在"}
                
                # 获取这些课程对应的所有周次记录
                week_records = db.query(Week).filter(Week.course_id.in_(course_ids)).all()
                
                all_assignments = []
                
                # 构建课程信息字典，避免重复查询
                course_info_dict = {course.course_id: {
                    "course_name": course.course_name,
                    "teacher_name": course.teacher_name
                } for course in courses}
                
                for week in week_records:
                    if week.assignments and isinstance(week.assignments, list):
                        for assignment_group in week.assignments:
                            if isinstance(assignment_group, list):
                                for assignment in assignment_group:
                                    assignment_with_info = assignment.copy() if isinstance(assignment, dict) else assignment
                                    if isinstance(assignment_with_info, dict):
                                        assignment_with_info["course_id"] = week.course_id
                                        course_info = course_info_dict.get(week.course_id, {})
                                        assignment_with_info["course_name"] = course_info.get("course_name", "未知课程")
                                        assignment_with_info["teacher_name"] = course_info.get("teacher_name", "未知教师")
                                    all_assignments.append(assignment_with_info)
                            elif isinstance(assignment_group, dict):
                                assignment_with_info = assignment_group.copy()
                                assignment_with_info["course_id"] = week.course_id
                                course_info = course_info_dict.get(week.course_id, {})
                                assignment_with_info["course_name"] = course_info.get("course_name", "未知课程")
                                assignment_with_info["teacher_name"] = course_info.get("teacher_name", "未知教师")
                                all_assignments.append(assignment_with_info)
                
                return {"code": "20000", "assignments": all_assignments}
        except SQLAlchemyError as e:
            logger.error(f"获取作业信息失败: {str(e)}")

    @staticmethod
    def select_assignment_by_student_id(student_id: str) -> dict:
        """根据 student_id 获取该学生所选课程的所有作业信息，包含 course_id、course_name 和 teacher_name 信息"""
        try:
            with get_db_session() as db:
                # 获取该学生选的所有课程ID
                selected_courses = db.query(SelectCourse).filter(SelectCourse.user_id == student_id).all()
                course_ids = [sc.course_id for sc in selected_courses]
                
                if not course_ids:
                    return {"code": "20040", "message": "该学生未选课或选课信息不存在"}
                
                # 获取这些课程的信息
                courses = db.query(Course).filter(Course.course_id.in_(course_ids)).all()
                
                # 获取这些课程对应的所有周次记录
                week_records = db.query(Week).filter(Week.course_id.in_(course_ids)).all()
                
                all_assignments = []
                
                # 构建课程信息字典，避免重复查询
                course_info_dict = {course.course_id: {
                    "course_name": course.course_name,
                    "teacher_name": course.teacher_name
                } for course in courses}
                
                for week in week_records:
                    if week.assignments and isinstance(week.assignments, list):
                        for assignment_group in week.assignments:
                            if isinstance(assignment_group, list):
                                for assignment in assignment_group:
                                    assignment_with_info = assignment.copy() if isinstance(assignment, dict) else assignment
                                    if isinstance(assignment_with_info, dict):
                                        assignment_with_info["course_id"] = week.course_id
                                        course_info = course_info_dict.get(week.course_id, {})
                                        assignment_with_info["course_name"] = course_info.get("course_name", "未知课程")
                                        assignment_with_info["teacher_name"] = course_info.get("teacher_name", "未知教师")
                                    all_assignments.append(assignment_with_info)
                            elif isinstance(assignment_group, dict):
                                assignment_with_info = assignment_group.copy()
                                assignment_with_info["course_id"] = week.course_id
                                course_info = course_info_dict.get(week.course_id, {})
                                assignment_with_info["course_name"] = course_info.get("course_name", "未知课程")
                                assignment_with_info["teacher_name"] = course_info.get("teacher_name", "未知教师")
                                all_assignments.append(assignment_with_info)
                
                return {"code": "20000", "assignments": all_assignments}
        except SQLAlchemyError as e:
            logger.error(f"获取学生作业信息失败: {str(e)}")
            return {"code": "20003", "message": str(e)}
        except Exception as e:
            logger.error(f"获取学生作业信息失败: {str(e)}")
            return {"code": "20003", "message": str(e)}

    @staticmethod
    def delete_assignment_by_courseweekuuid(data: DeleteAssignmentByCourseWeekUUID) -> dict:
        """根据 course_week_id 和 assignment uuid 删除指定的作业"""
        course_week_id: str = data.course_id+"_"+data.week_id
        try:
            with get_db_session() as db:
                week_record = db.query(Week).filter(Week.course_week_id == course_week_id).first()
                if not week_record:
                    return {"code": "20041", "message": "未找到该周次信息"}
                
                if week_record.assignments is None or not isinstance(week_record.assignments, list):
                    return {"code": "20042", "message": "该周次没有作业可删除"}
                
                # 查找并删除匹配的作业（处理双层嵌套列表结构）
                # assignments 结构: [[{uuid: "444", ...}], [{uuid: "255", ...}]]
                found = False
                
                for i, assignment_group in enumerate(week_record.assignments):
                    if isinstance(assignment_group, list):
                        # 遍历子列表中的每个作业字典
                        for j, assignment in enumerate(assignment_group):
                            if isinstance(assignment, dict) and assignment.get("uuid") == data.uuid:
                                # 找到匹配的作业，删除整个子数组
                                del week_record.assignments[i]
                                flag_modified(week_record, 'assignments')
                                found = True
                                logger.info(f"删除作业成功: uuid={data.uuid}, 位置=[{i}]")
                                break
                    elif isinstance(assignment_group, dict):
                        # 兼容直接是字典的情况（向后兼容）
                        if assignment_group.get("uuid") == data.uuid:
                            del week_record.assignments[i]
                            flag_modified(week_record, 'assignments')
                            found = True
                            logger.info(f"删除作业成功: uuid={data.uuid}, 位置=[{i}]")
                            break
                    
                    if found:
                        break
                
                if not found:
                    logger.warning(f"未找到指定的作业进行删除: uuid={data.uuid}")
                    return {"code": "20043", "message": "未找到指定的作业进行删除"}
                
                db.flush()
                return {"code": "20000", "message": "作业删除成功"}
        except SQLAlchemyError as e:
            logger.error(f"删除作业失败: {str(e)}")
            return {"code": "20044", "message": str(e)}
        
    @staticmethod
    def select_assignment_by_course_id(data: CourseID) -> dict:
        """根据 course_id 获取该课程的所有作业信息，包含 course_id、course_name、teacher_name 和 week_id 信息"""
        try:
            with get_db_session() as db:
                # 查询课程信息
                course = db.query(Course).filter(Course.course_id == data.course_id).first()
                if not course:
                    return {"code": "20045", "message": "未找到该课程信息"}
                
                # 查询该课程的所有周次记录
                week_records = db.query(Week).filter(Week.course_id == data.course_id).all()
                
                all_assignments = []
                
                for week in week_records:
                    if week.assignments and isinstance(week.assignments, list):
                        for assignment_group in week.assignments:
                            if isinstance(assignment_group, list):
                                for assignment in assignment_group:
                                    assignment_with_info = assignment.copy() if isinstance(assignment, dict) else assignment
                                    if isinstance(assignment_with_info, dict):
                                        assignment_with_info["course_id"] = course.course_id
                                        assignment_with_info["course_name"] = course.course_name
                                        assignment_with_info["teacher_name"] = course.teacher_name
                                        assignment_with_info["week_id"] = week.week_id
                                    all_assignments.append(assignment_with_info)
                            elif isinstance(assignment_group, dict):
                                assignment_with_info = assignment_group.copy()
                                assignment_with_info["course_id"] = course.course_id
                                assignment_with_info["course_name"] = course.course_name
                                assignment_with_info["teacher_name"] = course.teacher_name
                                assignment_with_info["week_id"] = week.week_id
                                all_assignments.append(assignment_with_info)
                
                return {"code": "20000", "assignments": all_assignments}
        except SQLAlchemyError as e:
            logger.error(f"获取课程作业信息失败: {str(e)}")
            return {"code": "20046", "message": str(e)}
        
    @staticmethod
    def select_assignment_by_assign_id(assign_id: str) -> dict:
        """根据 assign_id 获取作业信息"""
        try:
            with get_db_session() as db:
                # 查询 week 表中 assignments 字段，查找包含指定 assign_id 的作业
                week_records = db.query(Week).all()
                
                matching_assignments = []
                
                for week in week_records:
                    if week.assignments and isinstance(week.assignments, list):
                        for assignment_group in week.assignments:
                            if isinstance(assignment_group, list):
                                for assignment in assignment_group:
                                    if isinstance(assignment, dict) and assignment.get("assign_id") == assign_id:
                                        matching_assignments.append(assignment)
                            elif isinstance(assignment_group, dict):
                                if assignment_group.get("uuid") == assign_id:
                                    matching_assignments.append(assignment_group)
                
                if matching_assignments:
                    return {"code": "20000", "assignments": matching_assignments[0]}  # 返回第一个匹配的作业
                else:
                    return {"code": "20047", "message": "未找到对应的作业信息"}
        except SQLAlchemyError as e:
            logger.error(f"获取作业信息失败: {str(e)}")
            return {"code": "20048", "message": str(e)}