from sqlalchemy.exc import SQLAlchemyError, IntegrityError
from contextlib import contextmanager
from database import SessionLocal
import logging
from model.activity_date import Activity_Date
from schema.activity_date import AddActivityDate, ActivityID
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

class ActivityDateDao:
    @staticmethod
    def UpdateActivityDate(activity_date: AddActivityDate) -> dict:
        activity_date=Activity_Date(**activity_date.model_dump())
        activity_date.finish_time="本记录为活动本身，无结束时间"
        activity_date.user_id="本记录为活动本身，无用户"
        activity_date.user_id_activity_id=f"{activity_date.user_id}_{activity_date.activity_id}"
        try:
            with get_db_session() as db:
                existing_record = db.query(Activity_Date).filter_by(user_id_activity_id=activity_date.user_id_activity_id).first()
                if existing_record:
                    # 更新现有记录
                    existing_record.start_time = activity_date.start_time
                    existing_record.end_time = activity_date.end_time
                    existing_record.activity_id = activity_date.activity_id
                    existing_record.finish_time = activity_date.finish_time
                    existing_record.user_id = activity_date.user_id
                    db.flush()
                    return {"code": "20000", "message": "活动时间更新成功", "user_id_activity_id": existing_record.user_id_activity_id}
                else:
                    # 插入新记录
                    db.add(activity_date)
                    db.flush()
                    return {"code": "20000", "message": "活动时间插入成功", "user_id_activity_id": activity_date.user_id_activity_id}
        except IntegrityError as e:
            logger.error(f"插入或更新活动时间时发生完整性错误: {str(e)}")
            return {"code": "20003", "message": "完整性错误，可能是重复的提交"}
        except SQLAlchemyError as e:
            logger.error(f"插入或更新活动时间时发生数据库错误: {str(e)}")
            return {"code": "20003", "message": "数据库错误"}
        except Exception as e:
            logger.error(f"插入或更新活动时间时发生未知错误: {str(e)}")
            return {"code": "20003", "message": "未知错误"}
        
    @staticmethod
    def get_all_time_group_by_activity_id()->dict:
        """统计每个activity_id的开始时间和结束时间，去重"""
        try:
            with get_db_session() as db:
                # 按 activity_id 分组，获取每个活动的时间信息
                activities = db.query(Activity_Date).filter().all()
                
                # 使用字典进行去重，以 activity_id 作为键
                activity_dict = {}
                for activity in activities:
                    # 如果该 activity_id 还未记录，或者当前记录更新，则更新字典
                    if activity.activity_id not in activity_dict:
                        activity_dict[activity.activity_id] = {
                            "activity_id": activity.activity_id,
                            "start_time": activity.start_time,
                            "end_time": activity.end_time
                        }
                
                # 转换为列表
                activity_times = list(activity_dict.values())
                
                return {
                    "code": "20000",
                    "activity_times": activity_times,
                    # "total_activities": len(activity_times)
                }
        except Exception as e:
            logger.error(f"获取活动时间统计时发生错误: {str(e)}")
            return {"code": "20004", "message": str(e)}
        
    @staticmethod
    def insert_activity_date(activity_date: AddActivityDate) -> dict:
        activity_date=Activity_Date(**activity_date.model_dump())
        activity_date.user_id_activity_id=f"{activity_date.user_id}_{activity_date.activity_id}"
        try:
            with get_db_session() as db:
                existing_record = db.query(Activity_Date).filter_by(user_id_activity_id=activity_date.user_id_activity_id).first()
                if existing_record:
                    # 更新现有记录
                    existing_record.start_time = activity_date.start_time
                    existing_record.end_time = activity_date.end_time
                    existing_record.activity_id = activity_date.activity_id
                    existing_record.finish_time = activity_date.finish_time
                    existing_record.user_id = activity_date.user_id
                    db.flush()
                    return {"code": "20000", "message": "活动时间更新成功", "user_id_activity_id": existing_record.user_id_activity_id}
                else:
                    # 插入新记录
                    db.add(activity_date)
                    db.flush()
                    return {"code": "20000", "message": "活动时间插入成功", "user_id_activity_id": activity_date.user_id_activity_id}
        except IntegrityError as e:
            logger.error(f"插入或更新活动时间时发生完整性错误: {str(e)}")
            return {"code": "20003", "message": "完整性错误，可能是重复的提交"}
        except SQLAlchemyError as e:
            logger.error(f"插入或更新活动时间时发生数据库错误: {str(e)}")
            return {"code": "20003", "message": "数据库错误"}
        except Exception as e:
            logger.error(f"插入或更新活动时间时发生未知错误: {str(e)}")
            return {"code": "20003", "message": "未知错误"}
       
    @staticmethod
    def select_activity_date_by_user_id(user_id: str) -> dict:
        """获取当前用户在不同activity_id下的finish_time"""
        try:
            with get_db_session() as db:
                records = db.query(Activity_Date).filter(Activity_Date.user_id == user_id).all()
                
                # 按 activity_id 分类，只保留 finish_time
                activity_finish_times = []
                for record in records:
                    activity_finish_times.append({
                        "activity_id": record.activity_id,
                        "finish_time": record.finish_time
                    })
                
                return {"code": "20000", "activity_finish_times": activity_finish_times}
        except Exception as e:
            logger.error(f"获取用户活动完成时间失败: {str(e)}")
            return {"code": "20003", "message": str(e)}


