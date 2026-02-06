from src.utils.validators import is_valid_time, is_valid_time_range, is_valid_day

# -------- Time validation --------


def test_is_valid_time():
    assert is_valid_time("09:00")
    assert is_valid_time("23:59")
    assert not is_valid_time("24:00")
    assert not is_valid_time("9:00")
    assert not is_valid_time("aa:bb")
    assert not is_valid_time("")


def test_is_valid_time_range():
    assert is_valid_time_range("09:00", "10:00")
    assert is_valid_time_range("00:00", "00:01")
    assert not is_valid_time_range("10:00", "09:00")
    assert not is_valid_time_range("09:00", "09:00")
    assert not is_valid_time_range("aa:bb", "10:00")


# -------- Day validation --------


def test_is_valid_day():
    assert is_valid_day(1)
    assert is_valid_day("7")
    assert not is_valid_day(0)
    assert not is_valid_day(8)
    assert not is_valid_day("a")
