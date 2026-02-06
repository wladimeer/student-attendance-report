from src.domain.student import Student


def generate_report(students: list[Student]) -> list[str]:
    ordered_students = sorted(
        students,
        key=lambda s: s.total_minutes,
        reverse=True,
    )

    lines = []

    for student in ordered_students:
        days = len(student.days_attended)

        if days > 0:
            day_indicator = "day" if days == 1 else "days"

            lines.append(
                f"{student.name}: {student.total_minutes} minutes in {days} {day_indicator}"
            )
        else:
            lines.append(f"{student.name}: 0 minutes")

    return lines
