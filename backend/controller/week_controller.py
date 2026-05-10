import uuid
from fastapi import APIRouter
from fastapi import Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from schema.quiz_q import UpdateQuizQList
from service.user_service import UserService
from service.week_service import WeekService
from schema.week import AddWeek, CourseID, DeleteAssignmentByCourseWeekUUID, DeleteSurveyQBySuveryID, FileName, GetSurveyQBySurveyID, GetWeekByCourseID, InsertAssignmentToWeek, InsertMaterialToWeek, InsertQuizToWeek, InsertSurveyToWeek, StudentID, TeacherID, UpdateMaterials, UpdateQuizzes, UpdateSurveryQList, UpdateSurveys, WeekUpdateTitle,UpdateHomework,UpdateAssignment
from schema.quiz_q import SelectQuizByID

router = APIRouter()
security = HTTPBearer()
UserService = UserService()
WeekService = WeekService()


@router.post("/addweek")
async def add_week(
    addweek_data: AddWeek, credentials: HTTPAuthorizationCredentials = Depends(security)
):
    """添加周次信息"""
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}

    # 添加周次信息
    result = WeekService.add_week(addweek_data)
    return result


@router.post("/weekupdatetitle")
async def week_update_title(
    week_update_data: WeekUpdateTitle,
    credentials: HTTPAuthorizationCredentials = Depends(security),
):
    """更新周次标题"""
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}

    # 更新周次标题
    result = WeekService.week_update_title(week_update_data)
    return result


@router.post("/getweekbycourseid")
async def get_week_by_course_id(
    get_week_data: GetWeekByCourseID,
    credentials: HTTPAuthorizationCredentials = Depends(security),
):
    """根据课程ID获取周次信息"""
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}

    # 获取周次信息
    result = WeekService.get_week_by_course_id(get_week_data.course_id)
    return result


@router.post("/updatematerials")
async def update_materials(
    update_materials_data: UpdateMaterials,
    credentials: HTTPAuthorizationCredentials = Depends(security),
):
    """更新周次的教学材料"""
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}

    # 更新教学材料
    result = WeekService.update_materials(
        update_materials_data.course_week_id, update_materials_data.materials
    )
    return result


@router.post("/updatehomework")
async def update_homework(
    update_homework_data: UpdateHomework,
    credentials: HTTPAuthorizationCredentials = Depends(security),
):
    """更新周次的作业信息"""
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}

    # 更新作业信息
    result = WeekService.update_homework(
        update_homework_data.course_week_id, update_homework_data.assignments
    )
    return result

@router.post("/updatequizzes")
async def update_quizzes(
    update_quizzes_data: UpdateQuizzes,
    credentials: HTTPAuthorizationCredentials = Depends(security),
):
    """更新周次的测验信息"""
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}

    # 更新测验信息
    result = WeekService.update_quizzes(
        update_quizzes_data.course_week_id, update_quizzes_data.quizzes
    )
    return result   

@router.post("/updatesurveys")
async def update_surveys(
    update_surveys_data: UpdateSurveys,
    credentials: HTTPAuthorizationCredentials = Depends(security),
):
    """更新周次的调查问卷信息"""
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}

    # 更新调查问卷信息
    result = WeekService.update_surveys(
        update_surveys_data.course_week_id, update_surveys_data.surveys
    )
    return result

@router.post("/getallmaterials")
async def get_all_materials(
    credentials: HTTPAuthorizationCredentials = Depends(security),
):
    """获取所有周次的教学材料"""
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}

    # 获取所有教学材料
    result = WeekService.get_all_materials()
    return result

@router.post("/getallhomework")
async def get_all_homework(
    credentials: HTTPAuthorizationCredentials = Depends(security),
):
    """获取所有周次的作业信息"""
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}

    # 获取所有作业信息
    result = WeekService.get_all_homework()
    return result

@router.post("/updateassignment")
async def update_assignment(
    update_assignment_data: UpdateAssignment,
    credentials: HTTPAuthorizationCredentials = Depends(security),
):
    """更新周次的作业信息"""
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}

    # 更新作业信息
    result = WeekService.update_assignment(
        update_assignment_data.course_week_id, update_assignment_data.assignments
    )
    return result

@router.post("/selectallquizzes")
async def select_all_quizzes(
    credentials: HTTPAuthorizationCredentials = Depends(security),
):
    """获取所有周次的测验信息"""
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}

    # 获取所有测验信息
    result = WeekService.select_all_quizzes()
    return result

@router.post("/updatequizq")
async def update_quiz_q(
    quiz_list: UpdateQuizQList,
    credentials: HTTPAuthorizationCredentials = Depends(security),
):
    """批量添加或更新测验信息到 quiz_q 表"""
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}

    # 批量添加或更新测验信息
    result = WeekService.update_quiz_q(quiz_list)
    return result

@router.post("/selectquizbyid")
async def select_quiz_by_id(quiz_id: SelectQuizByID, credentials: HTTPAuthorizationCredentials = Depends(security)):
    """根据 quiz_id 获取测验信息"""
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}

    # 获取测验信息
    result = WeekService.select_quiz_by_id(quiz_id.quiz_id)
    return result

@router.post("/getallsurveys")
async def get_all_surveys(
    credentials: HTTPAuthorizationCredentials = Depends(security),
):
    """获取所有周次的调查问卷信息"""
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}

    # 获取所有调查问卷信息
    result = WeekService.get_all_surveys()
    return result

@router.post("/updatesurveybyid")
async def update_survey_by_id(
    update_survey_data: UpdateSurveys,
    credentials: HTTPAuthorizationCredentials = Depends(security),
):
    """根据调查问卷 ID 更新调查问卷信息"""
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}

    # 更新调查问卷信息
    result = WeekService.update_survey_by_id(update_survey_data)
    return result

@router.post("/get_suvery_q_by_suvery_id")
def get_suvery_q_by_suvery_id(suvery_id: GetSurveyQBySurveyID, credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    """根据调查问卷 ID 获取调查问卷问题信息"""
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}

    # 获取调查问卷问题信息
    result = WeekService.get_suvery_q_by_suvery_id(suvery_id.survey_id)
    return result

@router.post("/add_suvery_q")
def add_suvery_q(suvery_q_data: UpdateSurveryQList, credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    """添加调查问卷问题信息"""
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}

    # 添加调查问卷问题信息
    result = WeekService.add_suvery_q(suvery_q_data)
    return result

@router.post("/delete_suvery_q_by_suvery_id")
def delete_suvery_q_by_suvery_id(suvery_id: DeleteSurveyQBySuveryID, credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    """根据调查问卷 ID 删除调查问卷问题信息"""
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}

    # 删除调查问卷问题信息
    result = WeekService.delete_suvery_q_by_suvery_id(suvery_id)
    return result

@router.post("/count_survey_q_by_suvery_id")
def count_survey_q_by_suvery_id( credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    """统计每个调查问卷的问题数量"""
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}

    # 统计每个调查问卷的问题数量
    result = WeekService.count_survey_q_by_suvery_id()
    return result

@router.post("/insert_material_to_week")
def insert_material_to_week(data: InsertMaterialToWeek, credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    """向指定周次插入教学材料"""
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}

    # 插入教学材料
    result = WeekService.insert_material_to_week(data)
    return result

@router.post("/insert_assignment_to_week")
def insert_assignment_to_week(data: InsertAssignmentToWeek, credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    """向指定周次插入作业信息"""
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}

    # 插入作业信息
    result = WeekService.insert_assignment_to_week(data)
    return result

@router.post("/insert_quiz_to_week")
def insert_quiz_to_week(data: InsertQuizToWeek, credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    """向指定周次插入测验信息"""
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}

    # 插入测验信息
    result = WeekService.insert_quiz_to_week(data)
    return result

@router.post("/insert_survey_to_week")
def insert_survey_to_week(data: InsertSurveyToWeek, credentials: HTTPAuthorizationCredentials =
    Depends(security)) -> dict:
    """向指定周次插入调查问卷信息"""
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}

    # 插入调查问卷信息
    result = WeekService.insert_survey_to_week(data)
    return result

@router.post("/select_materials_by_course_id")
def select_materials_by_course_id(course_id: CourseID, credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    """根据课程ID获取所有周次的教学材料"""
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}

    # 获取教学材料
    result = WeekService.select_materials_by_course_id(course_id)
    return result

@router.post("/delete_material_from_week")
def delete_material_from_week(data: FileName, credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    """从指定周次删除教学材料"""
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}

    # 删除教学材料
    result = WeekService.delete_material_from_week(data)
    return result

@router.post("/update_assignment_to_week")
def update_assignment_to_week(data: InsertAssignmentToWeek, credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    """更新指定周次的作业信息"""
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}

    # 更新作业信息
    result = WeekService.update_assignment_to_week(data)
    return result

@router.post("/select_assignment_by_teacher_id")
def select_assignment_by_teacher_id(teacher_id: TeacherID, credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    """根据教师ID获取所有周次的作业信息"""
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}

    # 获取作业信息
    result = WeekService.select_assignment_by_teacher_id(teacher_id.teacher_id)
    return result

@router.post("/select_assignment_by_student_id")
def select_assignment_by_student_id(student_id: StudentID, credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    """根据学生ID获取所有周次的作业信息"""
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}

    # 获取作业信息
    result = WeekService.select_assignment_by_student_id(student_id.student_id)
    return result

@router.post("/delete_assignment_by_course_week_uuid")
def delete_assignment_by_course_week_uuid(data: DeleteAssignmentByCourseWeekUUID, credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    """根据课程ID、周次ID和作业UUID删除指定作业信息"""
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}

    # 删除作业信息
    result = WeekService.delete_assignment_by_courseweekuuid(data)
    return result

@router.post("/select_assignment_by_course_id")
def select_assignment_by_course_id(course_id: CourseID, credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    """根据课程ID获取所有周次的作业信息"""
    payload = UserService.user_verify(credentials.credentials)
    if payload.get("code") != "20000":
        return {"code": "20003", "message": "invalid token"}

    # 获取作业信息
    result = WeekService.select_assignment_by_course_id(course_id)
    return result