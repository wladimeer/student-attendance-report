from src.domain.student import Student
from src.domain.presence import Presence
from src.utils.time_utils import calculate_minutes

MIN_VALID_MINUTES = 5


class AttendanceService:
    def __init__(self):
        self.students: dict[str, Student] = {}

    def register_student(self, name: str):
        if name not in self.students:
            self.students[name] = Student(name)

    def register_presence(self, presence: Presence):
        if presence.student_name not in self.students:
            return

        minutes = calculate_minutes(presence.start, presence.end)

        if minutes < MIN_VALID_MINUTES:
            return

        student = self.students[presence.student_name]
        student.add_presence(presence.day, minutes)
