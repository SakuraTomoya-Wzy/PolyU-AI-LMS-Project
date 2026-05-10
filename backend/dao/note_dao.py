from sqlalchemy.exc import SQLAlchemyError, IntegrityError
from contextlib import contextmanager
from database import SessionLocal
import logging
import uuid
from model.note import Note
from schema.note import InsertNote, SelectNote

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

class NoteDAO:
    @staticmethod
    def insert_note(note_data: InsertNote) -> dict:
        """插入或更新笔记记录（upsert操作）"""
        with get_db_session() as db:
            try:
                # 查询是否已存在该 note_uuid 的记录
                existing_note = db.query(Note).filter(Note.note_uuid == note_data.note_uuid).first()
                
                if existing_note:
                    # 如果记录已存在，更新字段
                    existing_note.title = note_data.title
                    existing_note.content = note_data.content
                    existing_note.tags = note_data.tags
                    existing_note.user_id = note_data.user_id
                    existing_note.course_id = note_data.course_id
                    existing_note.week_id = note_data.week_id
                    existing_note.url_file_name = note_data.url_file_name
                    db.commit()
                    logger.info(f"Note updated successfully: {note_data.note_uuid}")
                    return {"code": "20000", "message": "Note updated successfully"}
                else:
                    # 如果记录不存在，插入新记录
                    new_note = Note(
                        note_uuid=str(uuid.uuid4()),
                        title=note_data.title,
                        content=note_data.content,
                        tags=note_data.tags,
                        user_id=note_data.user_id,
                        course_id=note_data.course_id,
                        week_id=note_data.week_id,
                        url_file_name=note_data.url_file_name,
                    )
                    db.add(new_note)
                    db.commit()
                    logger.info(f"Note inserted successfully: {note_data.note_uuid}")
                    return {"code": "20000", "message": "Note inserted successfully"}
                    
            except SQLAlchemyError as e:
                logger.error(f"Database error while upserting note: {e}")
                return {"code": "30002", "message": "Database error"}
            except Exception as ex:
                logger.error(f"Unexpected error while upserting note: {ex}")
                return {"code": "30003", "message": "Unknown error"}
            
    @staticmethod
    def select_note_by_course_week_id(data: SelectNote) -> dict:
        """根据课程ID和周次ID查询笔记记录"""
        with get_db_session() as db:
            try:
                notes = db.query(Note).filter(
                    Note.course_id == data.course_id,
                    Note.week_id == data.week_id
                ).all()
                
                note_list = []
                for note in notes:
                    note_list.append({
                        "note_uuid": note.note_uuid,
                        "title": note.title,
                        "content": note.content,
                        "tags": note.tags,
                        "user_id": note.user_id,
                        "course_id": note.course_id,
                        "week_id": note.week_id,
                        "url_file_name": note.url_file_name,
                    })
                
                logger.info(f"Notes retrieved successfully for course_id: {data.course_id}, week_id: {data.week_id}")
                return {"code": "20000", "message": "Notes retrieved successfully", "data": note_list}
                    
            except SQLAlchemyError as e:
                logger.error(f"Database error while retrieving notes: {e}")
                return {"code": "30002", "message": "Database error"}
            except Exception as ex:
                logger.error(f"Unexpected error while retrieving notes: {ex}")
                return {"code": "30003", "message": "Unknown error"}
            
    @staticmethod
    def delete_note_by_uuid(note_uuid: str) -> dict:
        """根据 note_uuid 删除笔记记录"""
        with get_db_session() as db:
            try:
                note_to_delete = db.query(Note).filter(Note.note_uuid == note_uuid).first()
                
                if note_to_delete:
                    db.delete(note_to_delete)
                    db.commit()
                    logger.info(f"Note deleted successfully: {note_uuid}")
                    return {"code": "20000", "message": "Note deleted successfully"}
                else:
                    logger.warning(f"Note not found for deletion: {note_uuid}")
                    return {"code": "30004", "message": "Note not found"}
                    
            except SQLAlchemyError as e:
                logger.error(f"Database error while deleting note: {e}")
                return {"code": "30002", "message": "Database error"}
            except Exception as ex:
                logger.error(f"Unexpected error while deleting note: {ex}")
                return {"code": "30003", "message": "Unknown error"}
            