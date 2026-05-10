from dao.oss_dao import OssDao
from schema.oss import FileUploadRequest

class OssService:
    def __init__(self):
        self.oss_dao = OssDao()

    def file_store(self, file_data: FileUploadRequest) -> dict:
        return self.oss_dao.file_store(file_data)