from uatgen.models import Suite, TestCase, parse_items
from uatgen.report import traceability, unknown_ids


def case(kind, rid):
    return TestCase(id="TC-001", requirement_ids=[rid], type=kind, priority="high", title="t",
                    preconditions="p", steps=["s"], test_data="d", expected_result="e")


def test_traceability():
    items = parse_items("AC-1.1: a\n- ac-1.2: b")
    suite = Suite(test_cases=[case("positive", "AC-1.1"), case("negative", "AC-9")])
    assert list(traceability(items, suite).status) == ["Partial", "Not covered"]
    assert unknown_ids(items, suite) == {"AC-9"}
