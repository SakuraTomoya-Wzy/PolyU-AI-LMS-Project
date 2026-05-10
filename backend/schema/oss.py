from pydantic import BaseModel

class FileUploadRequest(BaseModel):
    file_name: str
    class_id: str
    user_id: str
    description: str

class FileDownloadRequest(BaseModel):
    file_name: str
    inline: bool = True  # True 表示预览,False 表示下载

