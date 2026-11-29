import pytest
from assistant_core.errors import InvalidRequest
from assistant_core.tools import parse_credits


def test_h1_empty_input():
    with pytest.raises(InvalidRequest):
        parse_credits("")


def test_h1_zero_credits():
    assert parse_credits("tuition for 0 credits") == (0, 0)


def test_h1_very_large_value():
    assert parse_credits("tuition for 999999 credits") == (999999, 0)


def test_h1_vietnamese_text():
    assert parse_credits("học phí cho 18 tín chỉ và 2 retake") == (18, 2)


def test_h1_wrong_type():
    with pytest.raises((TypeError, AttributeError)):
        parse_credits(None)  # type: ignore[arg-type]