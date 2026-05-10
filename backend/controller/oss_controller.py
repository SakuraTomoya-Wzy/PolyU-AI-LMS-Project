from fastapi import APIRouter
from fastapi import Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

from oss_utils import create_presigned_url, create_presigned_put_url
from service.oss_service import OssService
from schema.oss import FileUploadRequest, FileDownloadRequest
from service.user_service import UserService

router = APIRouter()
security = HTTPBearer()
oss_service = OssService()
user_service = UserService()


@router.post("/file_upload")
def file_upload(File: FileUploadRequest, credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    #解析token获取用户信息
    payload = user_service.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}
    File.user_id = payload.get("payload").get("user_id")
    file_name = File.file_name
    #生成预签名上传URL
    response = create_presigned_put_url(file_name)
    File.file_name = response.get("file_name")
    #调用文件存储服务
    result = oss_service.file_store(File)
    message = ""
    if result.get("code") == "20000":
        message = "文件上传成功"
    elif result.get("code") == "30001":
        message = "文件已存在"
    elif result.get("code") == "30002":
        message = "数据库错误"
    else:
        message = "未知错误"

    return {
        "file_upload_url": response.get("file_upload_url"),
        "file_name": File.file_name,
        "code": result.get("code"),
        "message": message,
    }


@router.post("/file_download")
def file_download(File: FileDownloadRequest, credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    # 解析token获取用户信息
    payload = user_service.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}
    file_name = File.file_name
    inline = File.inline
    return {"file_download_url": create_presigned_url(file_name, inline=inline)}
