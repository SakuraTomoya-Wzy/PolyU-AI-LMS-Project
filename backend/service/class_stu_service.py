from dao.class_stu_dao import ClassStuDao
from schema.class_stu import ClassStuListReq
from model.class_stu import ClassStu


class ClassStuService:
    def __init__(self):
        self.class_stu_dao = ClassStuDao()

    def add_class_stu(self, req: ClassStuListReq) -> dict:
        data_list = []
        for item in req.stu_list:
            this_select_id=f"{req.class_id}_{item}"
            if not self.class_stu_dao.get_class_stu_by_select_id(this_select_id):
                this_date = ClassStu(
                    class_id=req.class_id,
                    class_name=req.class_name,
                    teacher_id=req.teacher_id,
                    stu_id=item,
                    select_id=this_select_id
                )
                data_list.append(this_date)
        result = self.class_stu_dao.add_class_stu(data_list)
        return result
    
    def get_class_stu_by_stu_id(self, stu_id: str) -> dict:
        result = self.class_stu_dao.get_class_stu_by_stu_id(stu_id)
        return result
