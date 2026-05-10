from dao.course_dao import CourseDao
from model.course import Course
from schema.course import AddManyStuToCourse, CourseID, DeleteSelectCourseByUserID, InsertCourse, UserID

class CourseService:
    def __init__(self):
        self.course_dao = CourseDao()

    def get_all_courses(self) -> dict:
        return self.course_dao.get_all_courses()
    
    def add_course(self, course_data: Course) -> dict:
        return self.course_dao.add_course(course_data)
    
    def get_selected_courses_by_user(self, user_id: str) -> dict:
        # 先获取用户的选课记录
        selected_result = self.course_dao.get_selected_courses_by_user(user_id)
        if selected_result.get("code") != "20000":
            return selected_result
        
        # 获取所有课程信息
        all_courses_result = self.course_dao.get_all_courses()
        if all_courses_result.get("code") != "20000":
            return all_courses_result
        
        # 提取选课记录中的 course_id 列表
        selected_course_ids = [sc["course_id"] for sc in selected_result.get("selected_courses", [])]
        
        # 根据 course_id 筛选出对应的课程信息
        courses_list = [
            course for course in all_courses_result.get("courses", [])
            if course["course_id"] in selected_course_ids
        ]
        
        return {"code": "20000", "courses": courses_list}
    
    def add_select_course(self, course_id: str, user_id: str) -> dict:
        return self.course_dao.add_select_course(course_id, user_id)
    
    def get_course_by_id(self, course_id: str) -> dict:
        return self.course_dao.get_course_by_id(course_id)
    
    def get_select_course_group_by_course_id(self, course_id: CourseID) -> dict:
        return self.course_dao.get_select_course_group_by_course_id(course_id)

    def insert_course(self, course: InsertCourse) -> dict:
        return self.course_dao.insert_course(course)
    
    def delete_select_course_by_user_id(self, data: DeleteSelectCourseByUserID) -> dict:
        return self.course_dao.delete_select_course_by_user_id(data)
    
    def insert_many_stu_to_course(self, data: AddManyStuToCourse) -> dict:
        return self.course_dao.insert_many_stu_to_course(data)
    
    def delete_course_by_id(self, course_id: str) -> dict:
        return self.course_dao.delete_course_by_id(course_id)
    
    def update_course_by_course_id(self, course: InsertCourse) -> dict:
        return self.course_dao.update_course_by_course_id(course)
    
    def select_course_by_teacher_id(self, teacher_id: UserID) -> dict:
        return self.course_dao.select_course_by_teacher_id(teacher_id)
    
    def select_course_by_student_id(self, student_id: UserID) -> dict:
        return self.course_dao.select_course_by_student_id(student_id)