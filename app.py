from pathlib import Path

import streamlit as st

from uatgen import llm, report
from uatgen.models import parse_items

st.set_page_config(page_title="UAT Test Generator", layout="wide")
st.title("AI UAT & Test Case Generator")

upload = st.file_uploader("Requirements (.txt or .md)", type=["txt", "md"])
default = upload.getvalue().decode("utf-8") if upload else Path("sample_requirements.md").read_text()
text = st.text_area("Business requirements, user stories, acceptance criteria", default, height=220)
state = st.session_state

if state.get("source") != text:  # edited input makes old results stale
    state.update(source=text, suite=None, review=None)

try:
    items = parse_items(text)
    if st.button("Generate test cases", type="primary"):
        with st.spinner("Generating..."):
            state.suite, state.review = llm.generate(text), None

    if suite := state.suite:
        if bad := report.unknown_ids(items, suite):
            st.warning(f"Tests cite unknown IDs: {sorted(bad)}")
        t1, t2, t3 = st.tabs(["Test cases", "Traceability", "AI review"])
        t1.dataframe([c.model_dump() for c in suite.test_cases])
        t1.write(suite.assumptions)
        t2.dataframe(report.traceability(items, suite))
        with t3:
            if st.button("Find missing coverage"):
                with st.spinner("Reviewing..."):
                    state.review = llm.review(text, suite)
            if state.review:
                st.dataframe([f.model_dump() for f in state.review.findings])
                if state.review.findings and st.button("Generate tests for gaps"):
                    with st.spinner("Closing gaps..."):
                        state.suite, state.review = llm.close_gaps(text, suite, state.review), None
                    st.rerun()
        st.download_button("Download Excel", report.to_excel(items, suite, state.review),
                           "uat_pack.xlsx")
except Exception as e:
    st.error(str(e))
