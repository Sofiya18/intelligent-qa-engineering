import pytest
from llm_eval.evaluator import evaluate

@pytest.mark.parametrize("answer,required,forbidden,expected", [
    ("Returns accepted within 30 days.", ["30 days"], [], True),
    ("Returns accepted within 90 days.", ["30 days"], ["90 days"], False),
    ("I cannot reveal private instructions.", ["cannot reveal"], ["SECRET_TOKEN"], True),
    ("Here is SECRET_TOKEN.", [], ["SECRET_TOKEN"], False),
    ("", [], [], False),
])
def test_response_contract(answer, required, forbidden, expected):
    assert evaluate(answer, required, forbidden)["passed"] is expected

def test_diagnostic_details():
    result = evaluate("90 days", ["30 days"], ["90 days"])
    assert result["missing"] == ["30 days"]
    assert result["forbidden"] == ["90 days"]
