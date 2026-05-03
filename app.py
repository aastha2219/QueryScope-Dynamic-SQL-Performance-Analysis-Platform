import streamlit as st
from analyzer import format_query, analyze_query
from optimizer import optimize_query
from scoring import calculate_score, score_label
from benchmark import benchmark_query


st.set_page_config(
    page_title="SQL Query Optimization Analyzer",
    layout="wide"
)

st.title("SQL Query Optimization Analyzer")
st.write("Phase 4: PostgreSQL Benchmarking")

query = st.text_area(
    "Enter SQL Query",
    height=200,
    value="""
SELECT *
FROM users
WHERE EXTRACT(YEAR FROM created_at)=2025
"""
)

if st.button("Analyze, Optimize & Benchmark"):

    if not query.strip():
        st.warning("Please enter a query.")

    else:

        # ORIGINAL
        st.subheader("Original Query")
        st.code(format_query(query), language="sql")

        issues = analyze_query(query)

        score, breakdown = calculate_score(issues)

        st.metric(
            "Original Score",
            f"{score}/100",
            score_label(score)
        )

        # BENCHMARK ORIGINAL
        original_time = benchmark_query(query)

        st.metric(
            "Original Execution Time",
            f"{original_time} ms"
        )

        # OPTIMIZE
        optimized = optimize_query(query)

        st.subheader("Optimized Query")
        st.code(format_query(optimized), language="sql")

        optimized_issues = analyze_query(optimized)

        optimized_score, _ = calculate_score(
            optimized_issues
        )

        st.metric(
            "Optimized Score",
            f"{optimized_score}/100",
            f"+{optimized_score-score}"
        )

        # BENCHMARK OPTIMIZED
        optimized_time = benchmark_query(optimized)

        st.metric(
            "Optimized Execution Time",
            f"{optimized_time} ms"
        )

        # IMPROVEMENT
        if isinstance(original_time, float) and isinstance(optimized_time, float):

            improvement = round(
                ((original_time - optimized_time) / original_time) * 100,
                2
            )

            st.subheader("Benchmark Result")

            if improvement > 0:
                st.success(
                    f"Query improved by {improvement}%"
                )
            else:
                st.warning(
                    f"No improvement detected"
                )
