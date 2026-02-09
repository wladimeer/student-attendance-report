from src.domain.service import AttendanceService
from src.domain.presence import Presence

# -------- Student registration --------


def test_register_student_and_presence():
    student_name = "Maria"

    service = AttendanceService()
    service.register_student(student_name)

    presence = Presence(student_name, 1, "09:00", "09:10", "R1")
    service.register_presence(presence)

    students = service.get_students()
    assert len(students) == 1

    student = students[0]
    assert student.name == student_name
    assert student.total_minutes == 10
    assert len(student.days_attended) == 1


# -------- Presence rules --------


def test_presence_for_unknown_student_is_ignored():
    student_name = "Juan"

    service = AttendanceService()

    presence = Presence(student_name, 1, "09:00", "09:10", "R1")
    service.register_presence(presence)

    students = service.get_students()
    assert students == []


def test_ignore_short_presence_for_existing_student():
    student_name = "Pablo"

    service = AttendanceService()
    service.register_student(student_name)

    presence = Presence(student_name, 1, "09:00", "09:03", "R1")
    service.register_presence(presence)

    students = service.get_students()
    assert len(students) == 1

    student = students[0]
    assert student.name == student_name
    assert student.total_minutes == 0
    assert len(student.days_attended) == 0


# -------- Multiple presences same day --------


def test_multiple_presences_same_day_count_day_once():
    student_name = "Lucia"

    service = AttendanceService()
    service.register_student(student_name)

    presence_1 = Presence(student_name, 2, "09:00", "10:00", "R1")
    presence_2 = Presence(student_name, 2, "11:00", "12:00", "R2")

    service.register_presence(presence_1)
    service.register_presence(presence_2)

    students = service.get_students()
    assert len(students) == 1

    student = students[0]
    assert student.name == student_name
    assert student.total_minutes == 120
    assert len(student.days_attended) == 1
