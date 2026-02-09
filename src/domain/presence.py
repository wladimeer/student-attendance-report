from dataclasses import dataclass


@dataclass(frozen=True)
class Presence:
    student_name: str
    day: int
    start: str
    end: str
    room: str
