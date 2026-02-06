from dataclasses import dataclass
from typing import Optional, Union

from src.domain.presence import Presence
from src.utils.validators import is_valid_day, is_valid_time_range

COMMAND_STUDENT = "Student"
COMMAND_PRESENCE = "Presence"


@dataclass
class StudentCommand:
    name: str


@dataclass
class PresenceCommand:
    presence: Presence


ParsedLine = Union[StudentCommand, PresenceCommand]


def parse_line(line: str) -> Optional[ParsedLine]:
    parts = line.strip().split()

    if not parts:
        return None

    command = parts[0]

    if command == COMMAND_STUDENT:
        if len(parts) < 2:
            return None

        return StudentCommand(name=parts[1])

    if command == COMMAND_PRESENCE:
        if len(parts) < 6:
            return None

        if not is_valid_time_range(parts[3], parts[4]):
            return None

        if not is_valid_day(parts[2]):
            return None

        return PresenceCommand(
            Presence(
                student_name=parts[1],
                day=int(parts[2]),
                start=parts[3],
                end=parts[4],
                room=parts[5],
            ),
        )

    return None
