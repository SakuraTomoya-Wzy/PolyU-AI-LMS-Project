import uuid
from fastapi import APIRouter
from fastapi import Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from service.course_service import CourseService
from service.user_service import UserService
from schema.course import AddCourse, AddManyStuToCourse,AddSelectCourse, CourseID, DeleteSelectCourseByUserID, GetCourseByID, InsertCourse, UserID
from model.course import Course


router = APIRouter()
security = HTTPBearer()
CourseService = CourseService()
UserService = UserService()

@router.post("/get_all_courses")
def get_all_courses(credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    # 解析token获取用户信息
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}
    # 获取所有课程信息
    result = CourseService.get_all_courses()
    return result

@router.post("/add_course")
def add_course(course_data: AddCourse, credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    # 解析token获取用户信息
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}
    # 添加课程信息
    course = Course(**course_data.model_dump())
    course.course_id = str(uuid.uuid4())  # 生成唯一的课程ID
    course.teacher_id = payload.get("payload").get("user_id")  # 设置教师ID为当前用户ID
    result = CourseService.add_course(course)
    return result

@router.post("/get_selected_courses")
def get_selected_courses(credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    # 解析token获取用户信息
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}
    user_id = payload.get("payload").get("user_id")
    # 获取该用户的所有选课记录
    result = CourseService.get_selected_courses_by_user(user_id)
    return result

@router.post("/add_select_course")
def add_select_course(add_info: AddSelectCourse, credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    # 解析token获取用户信息
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}
    user_id = payload.get("payload").get("user_id")
    # 添加选课记录
    result = CourseService.add_select_course(add_info.course_id, user_id)
    return result

@router.post("/get_course_by_id")
def get_course_by_id(course_id: GetCourseByID, credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    # 解析token获取用户信息
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}
    # 获取课程信息
    result = CourseService.get_course_by_id(course_id.course_id)
    return result

@router.post("/get_select_course_group_by_course_id")
def get_select_course_group_by_course_id(data:CourseID,credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    # 解析token获取用户信息
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}
    # 获取选课分组信息
    result = CourseService.get_select_course_group_by_course_id(data)
    return result

@router.post("/insert_course")
def insert_course(course: InsertCourse, credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    # 解析token获取用户信息
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}
    # 插入课程信息
    result = CourseService.insert_course(course)
    return result

@router.post("/delete_select_course_by_user_id")
def delete_select_course_by_user_id(data: DeleteSelectCourseByUserID, credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    # 解析token获取用户信息
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}
    # 删除用户的选课记录
    result = CourseService.delete_select_course_by_user_id(data)
    return result

@router.post("/insert_many_stu_to_course")
def insert_many_stu_to_course(data: AddManyStuToCourse, credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    # 解析token获取用户信息
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}
    # 插入多名学生到课程
    result = CourseService.insert_many_stu_to_course(data)
    return result

@router.post("/delete_course_by_id")
def delete_course_by_id(course_id: CourseID, credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    # 解析token获取用户信息
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}
    # 删除课程信息
    result = CourseService.delete_course_by_id(course_id.course_id)
    return result

@router.post("/update_course_by_course_id")
def update_course_by_course_id(course: InsertCourse, credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    # 解析token获取用户信息
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}
    # 更新课程信息
    result = CourseService.update_course_by_course_id(course)
    return result

@router.post("/select_course_by_teacher_id")
def select_course_by_teacher_id(teacher_id: UserID, credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    # 解析token获取用户信息
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}
    # 获取教师的所有课程信息
    result = CourseService.select_course_by_teacher_id(teacher_id)
    return result

@router.post("/select_course_by_student_id")
def select_course_by_student_id(student_id: UserID, credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    # 解析token获取用户信息
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}
    # 获取学生的所有课程信息
    result = CourseService.select_course_by_student_id(student_id)
    return result