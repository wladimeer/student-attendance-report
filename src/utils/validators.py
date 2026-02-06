import re
from datetime import datetime


def is_valid_time(time: str) -> bool:
    if not re.fullmatch(r"\d{2}:\d{2}", time):
        return False

    try:
        datetime.strptime(time, "%H:%M")
    except ValueError:
        return False

    return True


def is_valid_time_range(start: str, end: str) -> bool:
    if not is_valid_time(start) or not is_valid_time(end):
        return False

    start_dt = datetime.strptime(start, "%H:%M")
    end_dt = datetime.strptime(end, "%H:%M")

    return end_dt > start_dt


def is_valid_day(day: str | int) -> bool:
    try:
        day_int = int(day)
    except ValueError:
        return False

    return 1 <= day_int <= 7
