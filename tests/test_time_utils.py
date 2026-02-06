from src.utils.time_utils import calculate_minutes

# -------- Time calculation --------


def test_calculate_minutes():
    assert calculate_minutes("09:00", "09:05") == 5
    assert calculate_minutes("10:00", "10:30") == 30
    assert calculate_minutes("00:00", "00:00") == 0
    assert calculate_minutes("23:55", "23:59") == 4
    assert calculate_minutes("12:00", "12:01") == 1
    assert calculate_minutes("08:00", "09:00") == 60
    assert calculate_minutes("22:30", "23:10") == 40
