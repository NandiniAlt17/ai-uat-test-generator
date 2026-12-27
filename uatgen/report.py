from io import BytesIO

import pandas as pd

from .models import Review, Suite


def traceability(items: dict[str, str], suite: Suite) -> pd.DataFrame:
    rows = []
    for rid, text in items.items():
        cases = [c for c in suite.test_cases if rid in c.requirement_ids]
        types = [c.type for c in cases]
        missing = [t for t in ("positive", "negative") if t not in types]
        rows.append({
            "requirement": rid, "description": text,
            "test_cases": ", ".join(c.id for c in cases),
            **{t: types.count(t) for t in ("positive", "negative", "boundary", "exception")},
            "status": "Not covered" if not cases else "Partial" if missing else "Covered",
        })
    return pd.DataFrame(rows)


def unknown_ids(items: dict[str, str], suite: Suite) -> set[str]:
    return {r for c in suite.test_cases for r in c.requirement_ids} - set(items)


def _safe(value):
    # Stops spreadsheet formula injection from requirement or model text.
    return "'" + value if isinstance(value, str) and value.startswith(("=", "+", "-", "@")) else value


def to_excel(items: dict[str, str], suite: Suite, found: Review | None = None) -> bytes:
    cases = pd.DataFrame([{
        **c.model_dump(),
        "requirement_ids": ", ".join(c.requirement_ids),
        "steps": "\n".join(f"{i}. {s}" for i, s in enumerate(c.steps, 1)),
        "actual_result": "", "pass_fail": "", "tester": "",
    } for c in suite.test_cases])
    sheets = {
        "Test Cases": cases,
        "Traceability": traceability(items, suite),
        "Test Data": pd.DataFrame([{"test_case": c.id, "data_required": c.test_data}
                                   for c in suite.test_cases]),
        "Assumptions": pd.DataFrame({"assumption": suite.assumptions}),
    }
    if found:
        sheets["AI Review"] = pd.DataFrame([f.model_dump() for f in found.findings])
    out = BytesIO()
    with pd.ExcelWriter(out, engine="openpyxl") as writer:
        for name, df in sheets.items():
            df.apply(lambda col: col.map(_safe)).to_excel(writer, sheet_name=name, index=False)
            ws = writer.sheets[name]
            ws.freeze_panes = "B2"
            for col in ws.columns:
                ws.column_dimensions[col[0].column_letter].width = 28
    return out.getvalue()
