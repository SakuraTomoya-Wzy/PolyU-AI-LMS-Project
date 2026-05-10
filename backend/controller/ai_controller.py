from fastapi import APIRouter
from fastapi import Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from schema.ai import AIPIGAI, AssignID, ChatContent, ChatInContext,FileUrl, GenerateAssignment, GenerateNote, GeneratePlan, GenerateSurvey,TwoFileUrls
from utils.ai import ai_generate_note, ai_generate_plan, ai_pigai, chat_to_ai, chat_to_ai_incontext, zongjie_file as ai_zongjie_file, yulan_file as ai_yulan_file, pigai_two_file,generate_question
from utils.ai import generate_signle_question,generate_survey,ai_generate_assignment
from service.user_service import UserService
from service.week_service import WeekService

router = APIRouter()
security = HTTPBearer()
userService = UserService()
weekService = WeekService()

@router.post("/chat_without_context")
def chat_without_context(
    Chat: ChatContent, credentials: HTTPAuthorizationCredentials = Depends(security)
) -> dict:
    res = userService.user_verify(credentials.credentials)
    if res.get("code") != "20000":
        return {"code": "30000", "message": "invalid token"}
    return {"code": "20000", "response": chat_to_ai(Chat.content)}

@router.post("/chat_incontext")
def chat_in_context(
    Chat: ChatInContext, credentials: HTTPAuthorizationCredentials = Depends(security)
) -> dict:
    res = userService.user_verify(credentials.credentials)
    if res.get("code") != "20000":
        return {"code": "30000", "message": "invalid token"}
    answer = chat_to_ai_incontext(Chat)
    result_messages = Chat.messages.copy()
    result_messages.append({"role": answer[0].message.role, "content": answer[0].message.content})
    return {"code": "20000", "response": result_messages}

@router.post("/zongjie_file")
def zongjie_file_endpoint(url: FileUrl)-> dict:
    try:
        response = ai_zongjie_file(url.url)
        return {"code": "20000", "response": response}
    except Exception as e:
        return {"code": "20003", "message": str(e)}
    
@router.post("/yulan_file")
def yulan_file_endpoint(url: FileUrl)-> dict:
    try:
        response = ai_yulan_file(url.url)
        return {"code": "20000", "response": response}
    except Exception as e:
        return {"code": "20003", "message": str(e)}
    
@router.post("/grade_assignment")
def grade_assignment(file_urls: TwoFileUrls, credentials: HTTPAuthorizationCredentials = Depends(security)):
    try:
        response = pigai_two_file(file_urls)
        return response
    except Exception as e:
        return {"code": "20003", "message": str(e)}
    
@router.post("/generate_question")
def generate_question_endpoint(url: FileUrl)-> dict:
    try:
        response = generate_question(url.url)
        return {"code": "20000", "response": response}
    except Exception as e:
        return {"code": "20003", "message": str(e)}
    
@router.post("/generate_single_question")
def generate_single_question_endpoint(url: FileUrl)-> dict:
    try:
        response = generate_signle_question(url.url)
        return {"code": "20000", "response": response}
    except Exception as e:
        return {"code": "20003", "message": str(e)} 
    
@router.post("/generate_survey")
def generate_survey_endpoint(data: GenerateSurvey)-> dict:
    try:
        response = generate_survey(data)
        return {"code": "20000", "response": response}
    except Exception as e:
        return {"code": "20003", "message": str(e)}
    

@router.post("/ai_generate_plan")
def ai_generate_plan_controller(data: GeneratePlan) -> dict:
    """根据课程信息生成教学计划"""
    try:
        response = ai_generate_plan(data.course_name, data.course_description, data.start_date)
        return {"code": "20000", "response": response}
    except Exception as e:
        return {"code": "20003", "message": str(e)}
    
@router.post("/ai_generate_note")
def ai_generate_note_controller(data: GenerateNote, credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    """根据课程资料生成学习笔记"""
    res = userService.user_verify(credentials.credentials)
    if res.get("code") != "20000":
        return {"code": "30000", "message": "invalid token"}
    try:
        response = ai_generate_note(data)
        return {"code": "20000", "message": "笔记生成成功", "note": response}
    except Exception as e:
        return {"code": "20001", "message": f"分析时出错: {str(e)}"}
    
@router.post("/ai_generate_assignment")
def ai_generate_assignment_controller(data: GenerateAssignment, credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    """根据课程资料生成作业反馈"""
    res = userService.user_verify(credentials.credentials)
    if res.get("code") != "20000":
        return {"code": "30000", "message": "invalid token"}
    try:
        response = ai_generate_assignment(data)
        return {"code": "20000", "message": "作业反馈生成成功", "assignment_feedback": response}
    except Exception as e:
        return {"code": "20001", "message": f"分析时出错: {str(e)}"}
    
@router.post("/ai_pigai")
def ai_pigai_controller(data: AIPIGAI, credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    """根据学生作业和参考答案生成作业反馈"""
    res = userService.user_verify(credentials.credentials)
    if res.get("code") != "20000":
        return {"code": "30000", "message": "invalid token"}
    return ai_pigai(
        assign_title=data.assign_title,
        assign_content=data.assign_content,
        assign_answer=data.assign_answer,
        student_answer_file_name_url=data.student_answer_file_name_url
    )

@router.post("/ai_pigai_by_id")
def ai_pigai_by_id_controller(data: AssignID, credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    """根据作业ID生成作业反馈"""
    res = userService.user_verify(credentials.credentials)
    if res.get("code") != "20000":
        return {"code": "30000", "message": "invalid token"}
    result = weekService.select_assignment_by_assign_id(data.assign_id)
    if result.get("code") != "20000":
        return result

    assignment = result.get("assignments")
    return ai_pigai(
        assign_title=assignment.get("title"),
        assign_content=assignment.get("content"),
        assign_answer=assignment.get("answer"),
        student_answer_file_name_url=data.student_answer_file_name_url
    )