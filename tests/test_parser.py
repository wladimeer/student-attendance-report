from src.parser import parse_line, StudentCommand, PresenceCommand
from src.domain.presence import Presence

# -------- Student parsing --------


def test_parse_student():
    student_name = "Marco"
    command = parse_line(f"Student {student_name}")

    assert command is not None
    assert isinstance(command, StudentCommand)
    assert command.name == student_name


def test_parse_student_extra_spaces():
    student_name = "Marco"
    command = parse_line(f"  Student   {student_name}  ")

    assert command is not None
    assert isinstance(command, StudentCommand)
    assert command.name == student_name


# -------- Presence parsing --------


def test_parse_presence():
    command = parse_line(f"Presence Marco 1 09:00 10:00 R100")

    assert command is not None
    assert isinstance(command, PresenceCommand)

    presence = command.presence

    assert isinstance(presence, Presence)
    assert presence.student_name == "Marco"
    assert presence.day == 1
    assert presence.start == "09:00"
    assert presence.end == "10:00"
    assert presence.room == "R100"


def test_parse_presence_invalid_format():
    # Day out of range
    assert parse_line("Presence Marco 8 09:00 10:00 R100") is None
    # Incorrectly formatted time
    assert parse_line("Presence Marco 1 9am 10:00 R100") is None
    # Unknown command
    assert parse_line("Attend Marco 1 09:00 10:00 R100") is None
    # Empty line
    assert parse_line("") is None
    # Spaces only
    assert parse_line("    ") is None
