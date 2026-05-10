from pydantic import BaseModel

class ClassStuListReq(BaseModel):
    class_id: str
    class_name: str
    teacher_id: str
    stu_list: list[str]  # 学生列表