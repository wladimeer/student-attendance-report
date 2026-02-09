from src.domain.student import Student
from src.domain.presence import Presence
from src.utils.time_utils import calculate_minutes

MIN_VALID_MINUTES = 5


class AttendanceService:
    def __init__(self):
        self._students: dict[str, Student] = {}

    def get_students(self) -> list[Student]:
        return list(self._students.values())

    def register_student(self, name: str) -> None:
        if name not in self._students:
            self._students[name] = Student(name)

    def register_presence(self, presence: Presence) -> None:
        if presence.student_name not in self._students:
            return

        minutes = calculate_minutes(presence.start, presence.end)

        if minutes < MIN_VALID_MINUTES:
            return

        student = self._students[presence.student_name]
        student.add_presence(presence.day, minutes)
