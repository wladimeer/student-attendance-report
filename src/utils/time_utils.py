from datetime import datetime

SECONDS_PER_MINUTE = 60


def calculate_minutes(start: str, end: str) -> int:
    start_dt = datetime.strptime(start, "%H:%M")
    end_dt = datetime.strptime(end, "%H:%M")

    return int((end_dt - start_dt).total_seconds() / SECONDS_PER_MINUTE)
