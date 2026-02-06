class Student:
    def __init__(self, name: str):
        self.name = name
        self.total_minutes = 0
        self.days_attended = set()

    def add_presence(self, day: int, minutes: int):
        self.total_minutes += minutes
        self.days_attended.add(day)
