from exceptions import GroupIsFullError

class Group:
    """Клас для представлення групи студентів."""
    MAX_STUDENTS = 10

    def __init__(self, group_name: str):
        self.group_name = group_name
        self.students = []

    def add_student(self, student) -> None:
        """Додає студента до групи, якщо є місце."""
        if len(self.students) >= Group.MAX_STUDENTS:
            raise GroupIsFullError(
                f"Неможливо додати {student}. Група '{self.group_name}' вже містить {Group.MAX_STUDENTS} студентів."
            )
        self.students.append(student)

    def find_student(self, last_name: str):
        """
        Пошук студента за прізвищем.
        Повертає першого знайденого студента або None.
        """
        for student in self.students:
            if student.last_name == last_name:
                return student
        return None

    def delete_student(self, last_name: str) -> None:
        """Видаляє студента за прізвищем. Якщо не знайдено – нічого не робить."""
        self.students = [s for s in self.students if s.last_name != last_name]

    def __str__(self) -> str:
        student_list = "\n".join(str(s) for s in self.students)
        return f"Група '{self.group_name}':\n{student_list}"