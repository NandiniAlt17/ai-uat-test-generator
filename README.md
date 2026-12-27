# AI UAT & Test Case Generator
Turns requirements into positive, negative, boundary and exception tests with test data,
expected results, a traceability matrix and an AI coverage review.

## Run
    python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\Activate.ps1
    pip install -r requirements.txt
    export GEMINI_API_KEY=your-key                      # PowerShell: $env:GEMINI_API_KEY="your-key"
    export GEMINI_MODEL=gemini-3.1-flash-lite           # PowerShell: $env:GEMINI_MODEL="gemini-3.1-flash-lite"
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
