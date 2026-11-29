"""Happy-path tests — they all pass, yet the module has three bugs. Add your regression tests below."""
from grades_utils import add_grade, average, letter, top_n


def test_average_happy():
    assert average([8, 9, 10]) == 9.0


def test_top_n_happy():
    assert top_n({"An": 9, "Binh": 7, "Chi": 8}, 3)[0] == "An"


def test_add_grade_happy():
    assert add_grade("An", 8.0, {}) == {"An": [8.0]}


def test_letter():
    assert [letter(x) for x in (9, 7.5, 6, 4.5, 2)] == ["A", "B", "C", "D", "F"]

def test_bug1_average_empty():
    assert average([]) == 0.0

def test_bug2_top_n_returns_exact_count():
    scores = {"An": 8.0, "Binh": 9.5, "Chi": 7.0, "Dung": 8.5}
    assert len(top_n(scores, 3)) == 3

def test_bug3_add_grade_does_not_share_default_book():
    book_a = add_grade("An", 9.0)
    book_b = add_grade("Binh", 8.0)
    assert "An" not in book_b
# ---- your regression tests (one per bug report) -----------------------------
# def test_bug1_average_empty(): ...
# def test_bug2_top_n_returns_n(): ...
# def test_bug3_add_grade_new_book_each_time(): ...
