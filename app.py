import streamlit as st
from analyzer import format_query, analyze_query
from optimizer import optimize_query
from scoring import calculate_score, score_label
from benchmark import benchmark_query
from execution_plan import get_execution_plan, analyze_execution_plan


st.set_page_config(
    page_title="SQL Query Optimization Analyzer",
    layout="wide"
)

st.title("SQL Query Optimization Analyzer")
st.write("Phase 5: Execution Plan Analysis + Optimized Score")

query = st.text_area(
    "Enter SQL Query",
    height=200,
    value="""
SELECT *
FROM users
WHERE EXTRACT(YEAR FROM created_at)=2025
"""
)

if st.button("Analyze Full Query"):

    if not query.strip():
        st.warning("Please enter a query")

    else:

        # ---------------- ORIGINAL QUERY ----------------
        st.subheader("Original Query")
        st.code(format_query(query), language="sql")

        original_issues = analyze_query(query)
        original_score, _ = calculate_score(original_issues)

        st.metric(
            "Original Score",
            f"{original_score}/100",
            score_label(original_score)
        )

        original_time = benchmark_query(query)

        st.metric(
            "Original Execution Time",
            f"{original_time} ms"
        )

        # ---------------- EXECUTION PLAN ----------------
        st.subheader("Execution Plan")

        plan = get_execution_plan(query)

        st.code("\n".join(plan))

        findings = analyze_execution_plan(plan)

        st.subheader("Execution Plan Analysis")

        if findings:
            for finding in findings:

                severity = finding["severity"]

                if severity == "High":
                    st.error(
                        f"{finding['pattern']} → {finding['message']}"
                    )

                elif severity == "Medium":
                    st.warning(
                        f"{finding['pattern']} → {finding['message']}"
                    )

                else:
                    st.success(
                        f"{finding['pattern']} → {finding['message']}"
                    )

        # ---------------- OPTIMIZED QUERY ----------------
        optimized = optimize_query(query)

        st.subheader("Optimized Query")
        st.code(format_query(optimized), language="sql")

        # Optimized score
        optimized_issues = analyze_query(optimized)
        optimized_score, _ = calculate_score(optimized_issues)

        st.metric(
            "Optimized Score",
            f"{optimized_score}/100",
            f"+{optimized_score - original_score}"
        )

        # Optimized execution time
        optimized_time = benchmark_query(optimized)

        st.metric(
            "Optimized Execution Time",
            f"{optimized_time} ms"
        )

        # ---------------- FINAL IMPROVEMENT ----------------
        if (
            isinstance(original_time, float)
            and isinstance(optimized_time, float)
        ):

            time_improvement = round(
                ((original_time - optimized_time) / original_time) * 100,
                2
            )

            score_improvement = optimized_score - original_score

            st.subheader("Optimization Summary")

            col1, col2 = st.columns(2)

            with col1:
                st.metric(
                    "Score Improvement",
                    f"+{score_improvement}"
                )

            with col2:
                st.metric(
                    "Execution Improvement",
                    f"{time_improvement}%"
                )

            if time_improvement > 0:
                st.success(
                    f"Query optimized successfully "
                    f"({time_improvement}% faster)"
                )
            else:
                st.warning(
                    "No measurable execution improvement"
                )
