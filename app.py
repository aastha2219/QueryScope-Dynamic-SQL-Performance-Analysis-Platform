import streamlit as st
from analyzer import format_query, analyze_query


st.set_page_config(
    page_title="SQL Query Optimization Analyzer",
    layout="wide"
)

st.title("SQL Query Optimization Analyzer")
st.write("Phase 1: Query Parsing + Anti-Pattern Detection")

query = st.text_area(
    "Enter SQL Query",
    height=200,
    placeholder="""
SELECT *
FROM users
WHERE YEAR(created_at)=2025 OR status='active'
"""
)

if st.button("Analyze Query"):

    if not query.strip():
        st.warning("Please enter a query.")
    else:
        # Format Query
        formatted = format_query(query)

        st.subheader("Formatted Query")
        st.code(formatted, language="sql")

        # Analyze
        issues = analyze_query(query)

        st.subheader("Analysis Results")

        if issues:
            for issue in issues:
                severity = issue["severity"]

                if severity == "High":
                    st.error(
                        f"{issue['pattern']} → {issue['message']}"
                    )
                elif severity == "Medium":
                    st.warning(
                        f"{issue['pattern']} → {issue['message']}"
                    )
                else:
                    st.info(
                        f"{issue['pattern']} → {issue['message']}"
                    )
        else:
            st.success("No major anti-patterns detected.")
