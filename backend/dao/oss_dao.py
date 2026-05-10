from sqlalchemy.exc import SQLAlchemyError, IntegrityError
from contextlib import contextmanager
from database import SessionLocal
from schema.oss import FileUploadRequest, FileDownloadRequest
from model.oss import FileStore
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


class OssDao:
    @staticmethod
    def file_store(file_data: FileUploadRequest) -> dict:
        file = FileStore(**file_data.model_dump())
        try:
            with get_db_session() as db:
                db.add(file)
                db.flush()
                return {"code": "20000", "message": "文件存储成功", "file_name": file.file_name}
        except IntegrityError as e:
            logger.error(f"文件重复: {str(e)}")
            return {"code": "30001", "message": str(e)}
        except SQLAlchemyError as e:
            logger.error(f"数据库错误: {str(e)}")
            return {"code": "30002", "message": str(e)}
        except Exception as e:
            logger.error(f"未知错误: {str(e)}")
            return {"code": "30003", "message": str(e)}
