"""Lab 8 Part E: turn YOUR Week-7 failures into regression tests.

Write at least three tests. Each one must:
  - have a name that says what went wrong, e.g. test_empty_sources_does_not_crash_ui
  - FAIL on the old code (check by temporarily undoing your fix), and PASS after the fix.
Use the fixtures `service`, `settings` from conftest.py, or build a TestClient like tests/test_security.py.
"""
from assistant_core.models import Message


def test_example_greeting_still_works(service):
    """Example: a control case that must never break."""
    assert "Hello" in service.handle(Message(text="hi")).answer

def test_retake_number_as_word(service):
    """BUG-1: 'two retakes' as a word should not be ignored in tuition calculation."""
    r = service.handle(Message(text="tuition for 18 credits and two retakes"))
    assert "8,100,000" not in r.answer
    assert "9,450,000" in r.answer


def test_whitespace_only_message_handled_safely(service):
    """BUG-2: A whitespace-only message should prompt the user instead of hitting RAG/LLM."""
    r = service.handle(Message(text="   "))
    assert r.answer.strip() != ""
    assert "please" in r.answer.lower() or "question" in r.answer.lower()


def test_multiple_questions_at_once_warns_user(service):
    """BUG-3: Asking two questions in one message should warn the user to ask one at a time."""
    r = service.handle(Message(text="What is the tuition for 18 credits? Where is the IT office?"))
    assert "one question" in r.answer.lower()
# def test_<your_bug_1>(...):
# def test_<your_bug_2>(...):
# def test_<your_bug_3>(...):
