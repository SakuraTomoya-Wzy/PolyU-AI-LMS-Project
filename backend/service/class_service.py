import uuid
from dao.class_dao import ClassDao

class ClassService:
    def __init__(self):
        self.dao = ClassDao()

    def create_class(self, new_class):
        #自动生成唯一class_id
        new_class.class_id = str(uuid.uuid4())
        return self.dao.create_class(new_class)

    def get_all_classes(self):
        data = self.dao.get_all_classes()
        return {"code": "20000", "data": [c.__dict__ for c in data]}

    def update_class(self, updated_class):
        data = updated_class.model_dump(exclude={"class_id"}, exclude_none=False)
        # 过滤空字符串字段，防止覆盖
        clean_data = {k: v for k, v in data.items() if v not in [None, ""]}
        print("清理后的更新数据:", clean_data)
        if not clean_data:
            return {"code": "30002", "message": "没有需要更新的字段"}
        return self.dao.update_class(updated_class.class_id, clean_data)

        
    def delete_class(self, class_id):
        return self.dao.delete_class(class_id)

    def get_class_by_id(self, class_id):
        return self.dao.get_class_by_id(class_id)

    def get_classes_by_teacher_id(self, teacher_id):
        return self.dao.get_classes_by_teacher_id(teacher_id)
