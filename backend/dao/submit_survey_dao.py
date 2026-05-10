from sqlalchemy.exc import SQLAlchemyError, IntegrityError
from contextlib import contextmanager
from database import SessionLocal
import logging
import uuid
from schema.submit_survey import InsertSubmitSurvey
from model.submit_survey import SubmitSurvey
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


class SubmitSurveyDao:
    @staticmethod
    def insert_submit_survey(insertdata: InsertSubmitSurvey) -> dict:
        try:
            with get_db_session() as db:
                new_submit = SubmitSurvey(
                    uuid=str(uuid.uuid4()),
                    user_id=insertdata.user_id,
                    survey_id=insertdata.survey_id,
                    survey_title=insertdata.survey_title,
                    course=insertdata.course,
                    total_questions=insertdata.total_questions,
                    answered_count=insertdata.answered_count,
                    questions_and_answers=insertdata.questions_and_answers
                )
                db.add(new_submit)
                db.flush()
                return {"code": "20000", "message": "提交成功", "submit_uuid": new_submit.uuid}
        except IntegrityError as e:
            logger.error(f"插入提交的问卷时发生完整性错误: {str(e)}")
            return {"code": "20003", "message": "完整性错误，可能是重复的提交"}
        except SQLAlchemyError as e:
            logger.error(f"插入提交的问卷时发生数据库错误: {str(e)}")
            return {"code": "20003", "message": "数据库错误"}
        except Exception as e:
            logger.error(f"插入提交的问卷时发生未知错误: {str(e)}")
            return {"code": "20003", "message": "未知错误"}
        
    @staticmethod
    def get_count_of_submit_survey()->dict:
        try:
            with get_db_session() as db:
                # 按 survey_id 分组统计
                from sqlalchemy import func
                results = db.query(
                    SubmitSurvey.survey_id,
                    SubmitSurvey.survey_title,
                    func.count(SubmitSurvey.uuid).label('submit_count')
                ).group_by(SubmitSurvey.survey_id, SubmitSurvey.survey_title).all()
                
                # 构造返回数据
                survey_counts = []
                for survey_id, survey_title, count in results:
                    survey_counts.append({
                        "survey_id": survey_id,
                        "survey_title": survey_title,
                        "submit_count": count
                    })
                
                return {"code": "20000", "survey_counts": survey_counts, "total_surveys": len(survey_counts)}
        except Exception as e:
            logger.error(f"获取提交的问卷数量时发生错误: {str(e)}")
            return {"code": "20003", "message": str(e)}
        
    @staticmethod
    def get_count_submit_survey_by_user_id(user_id: str) -> dict:
        try:
            with get_db_session() as db:
                # 按 survey_id 和 user_id 分组统计
                from sqlalchemy import func
                results = db.query(
                    SubmitSurvey.survey_id,
                    SubmitSurvey.survey_title,
                    SubmitSurvey.course,
                    func.count(SubmitSurvey.uuid).label('submit_count')
                ).filter(SubmitSurvey.user_id == user_id).group_by(
                    SubmitSurvey.survey_id, 
                    SubmitSurvey.survey_title,
                    SubmitSurvey.course
                ).all()
                
                # 构造返回数据
                survey_counts = []
                for survey_id, survey_title, course, count in results:
                    survey_counts.append({
                        "survey_id": survey_id,
                        "survey_title": survey_title,
                        "course": course,
                        "submit_count": count
                    })
                
                return {
                    "code": "20000", 
                    "user_id": user_id,
                    "survey_counts": survey_counts,
                    "total_unique_surveys": len(survey_counts),
                    "total_submits": sum(item['submit_count'] for item in survey_counts)
                }
        except Exception as e:
            logger.error(f"获取用户提交的问卷时发生错误: {str(e)}")
            return {"code": "20003", "message": str(e)}
        
    @staticmethod
    def get_submit_survey_by_survey_id(survey_id: str) -> dict:
        try:
            with get_db_session() as db:
                submits = db.query(SubmitSurvey).filter(SubmitSurvey.survey_id == survey_id).all()
                submit_list = []
                
                # 用于统计每个问题的答案分布
                question_answer_stats = {}
                
                for submit in submits:
                    submit_list.append({
                        "uuid": submit.uuid,
                        "user_id": submit.user_id,
                        "survey_id": submit.survey_id,
                        "survey_title": submit.survey_title,
                        "course": submit.course,
                        "total_questions": submit.total_questions,
                        "answered_count": submit.answered_count,
                        "questions_and_answers": submit.questions_and_answers
                    })
                    
                    # 统计答案分布
                    if submit.questions_and_answers and isinstance(submit.questions_and_answers, list):
                        for qa in submit.questions_and_answers:
                            if isinstance(qa, dict):
                                question_text = qa.get("question_text", "")
                                answer = qa.get("answer", "")
                                
                                # 初始化问题统计
                                if question_text not in question_answer_stats:
                                    question_answer_stats[question_text] = {
                                        "question_text": question_text,
                                        "total_responses": 0,
                                        "answer_distribution": {}
                                    }
                                
                                # 统计答案
                                question_answer_stats[question_text]["total_responses"] += 1
                                answer_key = str(answer) if answer else "(空)"
                                if answer_key not in question_answer_stats[question_text]["answer_distribution"]:
                                    question_answer_stats[question_text]["answer_distribution"][answer_key] = 0
                                question_answer_stats[question_text]["answer_distribution"][answer_key] += 1
                
                # 转换为列表格式
                statistics = []
                for question_text, stats in question_answer_stats.items():
                    # 计算每个答案的百分比
                    answer_stats = []
                    total = stats["total_responses"]
                    for answer, count in stats["answer_distribution"].items():
                        answer_stats.append({
                            "answer": answer,
                            "count": count,
                            "percentage": round((count / total * 100) if total > 0 else 0, 2)
                        })
                    
                    statistics.append({
                        "question_text": question_text,
                        "total_responses": total,
                        "answer_statistics": answer_stats
                    })
                
                return {
                    "code": "20000",
                    "survey_id": survey_id,
                    "total_submits": len(submit_list),
                    # "submits": submit_list,
                    "statistics": statistics
                }
        except Exception as e:
            logger.error(f"获取用户提交的问卷时发生错误: {str(e)}")
            return {"code": "20003", "message": str(e)}