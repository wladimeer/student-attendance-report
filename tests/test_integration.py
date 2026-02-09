from src.parser import parse_line, StudentCommand, PresenceCommand
from src.domain.service import AttendanceService
from src.report import generate_report


def test_full_flow_from_input_to_output():
    input_lines = [
        "Student Marco\n",
        "Student David\n",
        "Student Fran\n",
        "Presence Marco 1 09:02 10:17 R100\n",
        "Presence Marco 3 10:58 12:05 R205\n",
        "Presence David 5 14:02 15:46 F505\n",
    ]

    service = AttendanceService()

    for line in input_lines:
        command = parse_line(line)

        if isinstance(command, StudentCommand):
            service.register_student(command.name)
        elif isinstance(command, PresenceCommand):
            service.register_presence(command.presence)

    report = generate_report(list(service.students.values()))

    assert report == [
        "Marco: 142 minutes in 2 days",
        "David: 104 minutes in 1 day",
        "Fran: 0 minutes",
    ]
