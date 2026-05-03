import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd

from analyzer import format_query, analyze_query
from optimizer import optimize_query
from scoring import calculate_score, score_label
from benchmark import benchmark_query
from execution_plan import get_execution_plan, analyze_execution_plan
from index_recommender import recommend_indexes


st.set_page_config(
    page_title="SQL Query Optimization Analyzer",
    layout="wide"
)

st.title("SQL Query Optimization Analyzer")
st.subheader("Phase 7 — Index Recommendation Engine")


query = st.text_area(
    "Enter SQL Query",
    height=200,
    value="""
SELECT *
FROM users
WHERE EXTRACT(YEAR FROM created_at)=2025
"""
)

if st.button("Analyze Query"):

    if not query.strip():
        st.warning("Please enter a query")

    else:

        # ORIGINAL
        original_issues = analyze_query(query)
        original_score, _ = calculate_score(original_issues)
        original_time = benchmark_query(query)

        # OPTIMIZED
        optimized_query = optimize_query(query)
        optimized_issues = analyze_query(optimized_query)
        optimized_score, _ = calculate_score(optimized_issues)
        optimized_time = benchmark_query(optimized_query)

        # TOP METRICS
        st.subheader("Performance Metrics")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric(
                "Original Score",
                f"{original_score}/100"
            )

        with col2:
            st.metric(
                "Optimized Score",
                f"{optimized_score}/100",
                f"+{optimized_score-original_score}"
            )

        with col3:
            st.metric(
                "Original Time",
                f"{original_time} ms"
            )

        with col4:
            st.metric(
                "Optimized Time",
                f"{optimized_time} ms"
            )

        # QUERY DISPLAY
        left, right = st.columns(2)

        with left:
            st.subheader("Original Query")
            st.code(format_query(query), language="sql")

        with right:
            st.subheader("Optimized Query")
            st.code(format_query(optimized_query), language="sql")

        # CHARTS
        st.subheader("Performance Comparison")

        chart_col1, chart_col2 = st.columns(2)

        with chart_col1:

            fig_time = go.Figure(data=[
                go.Bar(
                    x=["Original", "Optimized"],
                    y=[original_time, optimized_time]
                )
            ])

            fig_time.update_layout(
                title="Execution Time Comparison",
                yaxis_title="Milliseconds"
            )

            st.plotly_chart(fig_time)

        with chart_col2:

            fig_score = go.Figure(data=[
                go.Bar(
                    x=["Original", "Optimized"],
                    y=[original_score, optimized_score]
                )
            ])

            fig_score.update_layout(
                title="Performance Score Comparison",
                yaxis_title="Score"
            )

            st.plotly_chart(fig_score)

        # ISSUE SEVERITY PIE
        st.subheader("Issue Severity Distribution")

        severities = [issue["severity"] for issue in original_issues]

        if severities:

            severity_df = pd.DataFrame({
                "Severity": severities
            })

            fig_pie = px.pie(
                severity_df,
                names="Severity",
                title="Detected Issue Distribution"
            )

            st.plotly_chart(fig_pie)

        # EXECUTION PLAN
        st.subheader("Execution Plan")

        plan = get_execution_plan(query)

        st.code("\n".join(plan))

        # PLAN ANALYSIS
        findings = analyze_execution_plan(plan)

        st.subheader("Execution Plan Insights")

        for finding in findings:

            if finding["severity"] == "High":
                st.error(
                    f"{finding['pattern']} → {finding['message']}"
                )

            elif finding["severity"] == "Medium":
                st.warning(
                    f"{finding['pattern']} → {finding['message']}"
                )

            else:
                st.success(
                    f"{finding['pattern']} → {finding['message']}"
                )

        # INDEX RECOMMENDATIONS
        st.subheader("Recommended Indexes")

        recommendations = recommend_indexes(query)

        if recommendations:

            for rec in recommendations:

                st.info(
                    f"{rec['type']} Index\n\n"
                    f"{rec['reason']}"
                )

                st.code(rec["sql"], language="sql")

        else:
            st.success(
                "No additional index recommendations."
            )

        # SUMMARY
        st.subheader("Optimization Summary")

        if (
            isinstance(original_time, float)
            and isinstance(optimized_time, float)
            and original_time > 0
        ):

            improvement = round(
                ((original_time - optimized_time) / original_time) * 100,
                2
            )

            st.success(
                f"Execution improved by {improvement}%"
            )
