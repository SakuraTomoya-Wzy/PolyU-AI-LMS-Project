import uuid
from fastapi import APIRouter
from fastapi import Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from service.user_service import UserService
from schema.note import InsertNote, NoteUUID, SelectNote
from service.note_service import NoteService


router = APIRouter()
security = HTTPBearer()
UserService = UserService()
NoteService = NoteService()

@router.post("/insert_note")
def insert_note(note: InsertNote, credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    # 解析token获取用户信息
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}
    note.user_id = payload.get("payload").get("user_id")
    # 调用笔记服务插入笔记
    return NoteService.insert_note(note)

@router.post("/select_note_by_course_week_id")
def select_note_by_course_week_id(data: SelectNote, credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    # 解析token获取用户信息
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}
    # 调用笔记服务查询笔记
    return NoteService.select_note_by_course_week_id(data)

@router.post("/delete_note_by_uuid")
def delete_note_by_uuid(data: NoteUUID, credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    # 解析token获取用户信息
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}
    # 调用笔记服务删除笔记
    return NoteService.delete_note_by_uuid(data.note_uuid)