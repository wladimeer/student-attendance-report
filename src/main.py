import sys

from src.parser import parse_line, StudentCommand, PresenceCommand
from src.domain.service import AttendanceService
from src.report import generate_report


def main():
    if len(sys.argv) != 2:
        print("Usage: python main.py <input_file>")
        sys.exit(1)

    service = AttendanceService()

    with open(sys.argv[1], "r") as file:
        for line in file:
            command = parse_line(line)

            if not command:
                continue

            if isinstance(command, StudentCommand):
                service.register_student(command.name)
            elif isinstance(command, PresenceCommand):
                service.register_presence(command.presence)

    report = generate_report(list(service.students.values()))

    for line in report:
        print(line)


if __name__ == "__main__":
    main()
