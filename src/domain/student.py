from dataclasses import dataclass, field


@dataclass
class Student:
    name: str
    total_minutes: int = 0
    days_attended: set[int] = field(default_factory=set)

    def add_presence(self, day: int, minutes: int) -> None:
        self.total_minutes += minutes
        self.days_attended.add(day)
