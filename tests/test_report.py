from src.domain.student import Student
from src.report import generate_report


def test_generate_report_orders_and_formats_output():
    student_1 = Student("Marco")
    student_1.total_minutes = 142
    student_1.days_attended = {1, 3}

    student_2 = Student("David")
    student_2.total_minutes = 104
    student_2.days_attended = {5}

    student_3 = Student("Fran")

    report = generate_report([student_1, student_2, student_3])

    assert report == [
        "Marco: 142 minutes in 2 days",
        "David: 104 minutes in 1 day",
        "Fran: 0 minutes",
    ]
