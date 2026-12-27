# AI UAT & Test Case Generator
Turns requirements into positive, negative, boundary and exception tests with test data,
expected results, a traceability matrix and an AI coverage review.

## Run
    python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
    pip install -r requirements.txt
    export ANTHROPIC_API_KEY=your-key                   # PowerShell: $env:ANTHROPIC_API_KEY="your-key"
    streamlit run app.py
    python -m pytest

## Design
- Each requirement line needs an ID: `BR-1`, `US-1`, `AC-1.1`.
- The traceability matrix is computed in code, not by the model. "Covered" means at least
  one positive and one negative test; it does not prove the tests are good.
- Human sign-off is required. Do not send confidential client data without approval.

## Next steps
Jira/Azure DevOps import, Salesforce-specific checks (profiles, validation rules, flows),
reviewer approval and version history.
