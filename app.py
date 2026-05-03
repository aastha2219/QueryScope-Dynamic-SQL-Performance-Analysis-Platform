import streamlit as st
from analyzer import format_query, analyze_query
from optimizer import optimize_query
from scoring import calculate_score, score_label


st.set_page_config(
    page_title="SQL Query Optimization Analyzer",
    layout="wide"
)

st.title("SQL Query Optimization Analyzer")
st.write("Phase 3: Performance Scoring Engine")

query = st.text_area(
    "Enter SQL Query",
    height=200,
    placeholder="""
SELECT *
FROM users
WHERE YEAR(created_at)=2025 OR status='active'
"""
)

if st.button("Analyze & Optimize"):

    if not query.strip():
        st.warning("Please enter a query.")

    else:

        # ORIGINAL QUERY
        st.subheader("Original Query")
        st.code(format_query(query), language="sql")

        issues = analyze_query(query)

        st.subheader("Issues Detected")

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

        # SCORE ORIGINAL
        original_score, original_breakdown = calculate_score(issues)

        st.subheader("Performance Score")

        st.metric(
            label="Original Query Score",
            value=f"{original_score}/100",
            delta=score_label(original_score)
        )

        # DEDUCTIONS
        if original_breakdown:
            st.write("Score Breakdown")

            for item in original_breakdown:
                st.write(
                    f"- {item['issue']} : -{item['deduction']} points"
                )

        # OPTIMIZE
        optimized = optimize_query(query)

        st.subheader("Optimized Query")
        st.code(format_query(optimized), language="sql")

        optimized_issues = analyze_query(optimized)

        optimized_score, _ = calculate_score(optimized_issues)

        st.metric(
            label="Optimized Query Score",
            value=f"{optimized_score}/100",
            delta=f"+{optimized_score - original_score}"
        )

        # SUMMARY
        st.subheader("Optimization Summary")

        if optimized_score > original_score:
            st.success(
                f"Optimization improved performance by "
                f"{optimized_score - original_score} points."
            )

        elif optimized_score == original_score:
            st.info("No measurable score improvement.")

        else:
            st.warning("Optimization reduced score.")
