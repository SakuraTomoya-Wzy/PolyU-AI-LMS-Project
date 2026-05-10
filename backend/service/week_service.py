from schema.quiz_q import UpdateQuizQList
from dao.week_dao import WeekDao
from schema.week import (
    AddWeek,
    CourseID,
    DeleteAssignmentByCourseWeekUUID,
    FileName,
    InsertAssignmentToWeek,
    InsertMaterialToWeek,
    InsertQuizToWeek,
    InsertSurveyToWeek,
    UpdateSurveryQList,
    UpdateSurveys,
    WeekUpdateTitle,
    DeleteSurveyQBySuveryID,
)


class WeekService:
    def __init__(self):
        self.week_dao = WeekDao()

    def add_week(self, addweek_data: AddWeek) -> dict:
        addweek_data.course_week_id = addweek_data.course_id + addweek_data.week_id
        return self.week_dao.add_week(addweek_data)

    def week_update_title(self, week_update_data: WeekUpdateTitle) -> dict:
        week_update_data.course_week_id = (
            week_update_data.course_id + week_update_data.week_id
        )
        return self.week_dao.week_update_title(week_update_data)

    def get_week_by_course_id(self, course_id: str) -> dict:
        return self.week_dao.get_week_by_course_id(course_id)

    def update_materials(
        self, course_week_id: str, materials: list[dict] | None
    ) -> dict:
        return self.week_dao.update_materials(
            course_week_id, materials[0] if materials else None
        )

    def update_homework(
        self, course_week_id: str, assignments: list[dict] | None
    ) -> dict:
        return self.week_dao.update_assignments(
            course_week_id, assignments[0] if assignments else None
        )

    def update_quizzes(self, course_week_id: str, quizzes: list[dict] | None) -> dict:
        return self.week_dao.update_quizzes(
            course_week_id, quizzes[0] if quizzes else None
        )

    def update_surveys(self, course_week_id: str, surveys: list[dict] | None) -> dict:
        return self.week_dao.update_surveys(
            course_week_id, surveys[0] if surveys else None
        )

    def get_all_materials(self) -> dict:
        return self.week_dao.get_all_materials()

    def get_all_homework(self) -> dict:
        return self.week_dao.get_all_assignments()

    def update_assignment(
        self, course_week_id: str, assignments: list[dict] | None
    ) -> dict:
        return self.week_dao.update_assignment(assignments[0] if assignments else None)

    def select_all_quizzes(self) -> dict:
        return self.week_dao.select_all_quizzes()

    def update_quiz_q(self, quiz_list: UpdateQuizQList) -> dict:
        return self.week_dao.update_quiz_q(quiz_list)

    def select_quiz_by_id(self, quiz_id: str) -> dict:
        return self.week_dao.select_quiz_by_id(quiz_id)

    def get_all_surveys(self) -> dict:
        return self.week_dao.get_all_suverys()

    def update_survey_by_id(self, survey_list: UpdateSurveys) -> dict:
        return self.week_dao.update_survey_by_id(
            survey_list.surveys[0] if survey_list.surveys else None
        )

    def get_suvery_q_by_suvery_id(self, suvery_id: str) -> dict:
        return self.week_dao.get_suvery_q_by_suvery_id(suvery_id)

    def add_suvery_q(self, suvery_q_data: UpdateSurveryQList) -> dict:
        return self.week_dao.add_suvery_q(suvery_q_data)

    def delete_suvery_q_by_suvery_id(self, suvery_id: DeleteSurveyQBySuveryID) -> dict:
        return self.week_dao.delete_survey_q_by_survey_id(suvery_id.survey_id)

    def count_survey_q_by_suvery_id(self) -> dict:
        return self.week_dao.count_num_of_q_by_survey()
    
    def insert_material_to_week(self, data: InsertMaterialToWeek) -> dict:
        return self.week_dao.insert_material_to_week(data)
    
    def insert_assignment_to_week(self, data: InsertAssignmentToWeek) -> dict:
        return self.week_dao.insert_assignment_to_week(data)
    
    def insert_quiz_to_week(self, data: InsertQuizToWeek) -> dict:
        return self.week_dao.insert_quiz_to_week(data)
    
    def insert_survey_to_week(self, data: InsertSurveyToWeek) -> dict:
        return self.week_dao.insert_survey_to_week(data)
    
    def select_materials_by_course_id(self, course_id: CourseID) -> dict:
        return self.week_dao.select_materials_by_course_id(course_id)
    
    def delete_material_from_week(self, data: FileName) -> dict:
        return self.week_dao.delete_material_from_week(data)

    def update_assignment_to_week(self,data: InsertAssignmentToWeek) -> dict:
        return self.week_dao.update_assignment_to_week(data)

    def select_assignment_by_teacher_id(self, teacher_id: str) -> dict:
        return self.week_dao.select_assignment_by_teacher_id(teacher_id)
    
    def select_assignment_by_student_id(self, student_id: str) -> dict:
        return self.week_dao.select_assignment_by_student_id(student_id)
    
    def delete_assignment_by_courseweekuuid(self, data:DeleteAssignmentByCourseWeekUUID) -> dict:
        return self.week_dao.delete_assignment_by_courseweekuuid(data)
    
    def select_assignment_by_course_id(self, course_id: CourseID) -> dict:
        return self.week_dao.select_assignment_by_course_id(course_id)
    
    def select_assignment_by_assign_id(self, assign_id: str) -> dict:
        return self.week_dao.select_assignment_by_assign_id(assign_id)