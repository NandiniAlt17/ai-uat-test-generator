import re
from typing import Literal
from pydantic import BaseModel, Field

CaseType = Literal["positive", "negative", "boundary", "exception"]
ITEM = re.compile(r"^\W*((?:BR|US|AC)-\d+(?:\.\d+)*)\s*[:\-]\s*(.+)$", re.I)


def parse_items(text: str) -> dict[str, str]:
    """Lines such as 'AC-1.1: ...' become traceable items."""
    items = {}
    for line in text.splitlines():
        if m := ITEM.match(line.strip()):
            key = m[1].upper()
            if key in items:
                raise ValueError(f"Duplicate requirement ID: {key}")
            items[key] = m[2].strip()
    return items


class TestCase(BaseModel):
    id: str = ""
    requirement_ids: list[str] = Field(min_length=1)
    type: CaseType
    priority: Literal["high", "medium", "low"]
    title: str
    preconditions: str
    steps: list[str] = Field(min_length=1)
    test_data: str
    expected_result: str


class Suite(BaseModel):
    test_cases: list[TestCase]
    assumptions: list[str] = []


class Finding(BaseModel):
    requirement_id: str
    severity: Literal["high", "medium", "low"]
    gap: str
    suggested_test: str


class Review(BaseModel):
    findings: list[Finding]
