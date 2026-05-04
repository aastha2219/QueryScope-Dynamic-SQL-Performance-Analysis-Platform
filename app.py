import streamlit as st
import plotly.graph_objects as go

from analyzer import format_query, analyze_query
from optimizer import optimize_query
from scoring import calculate_score
from benchmark import benchmark_query
from execution_plan import get_execution_plan, analyze_execution_plan
from index_recommender import recommend_indexes
from db import get_connection


# PAGE CONFIG
st.set_page_config(
    page_title="SQL Performance Intelligence Dashboard",
    layout="wide",
    initial_sidebar_state="expanded"
)


# SESSION STATE
if "connected" not in st.session_state:
    st.session_state.connected = False

if "db_config" not in st.session_state:
    st.session_state.db_config = None


# CSS
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #020617, #0F172A);
    color: white;
}

[data-testid="metric-container"] {
    background: rgba(255,255,255,0.06);
    backdrop-filter: blur(14px);
    border-radius: 20px;
    border: 1px solid rgba(255,255,255,0.12);
    padding: 18px;
}

.stButton > button {
    background: linear-gradient(135deg, #3B82F6, #8B5CF6);
    color: white;
    border-radius: 14px;
    border: none;
    font-weight: 700;
}

textarea {
    background: rgba(255,255,255,0.05) !important;
    color: white !important;
    border-radius: 14px !important;
}

section[data-testid="stSidebar"] {
    background: #111827;
}
</style>
""", unsafe_allow_html=True)


# SIDEBAR
st.sidebar.title("Database Connection")

db_host = st.sidebar.text_input("Host", "127.0.0.1")
db_port = st.sidebar.text_input("Port", "5432")
db_name = st.sidebar.text_input("Database", "postgres")
db_user = st.sidebar.text_input("Username", "postgres")
db_password = st.sidebar.text_input("Password", type="password")


db_config = {
    "host": db_host,
    "port": db_port,
    "database": db_name,
    "user": db_user,
    "password": db_password
}


# CONNECT
if st.sidebar.button("Connect Database"):
    try:
        conn = get_connection(db_config)
        conn.close()

        st.session_state.connected = True
        st.session_state.db_config = db_config

        st.sidebar.success("Connected Successfully")

    except Exception as e:
        st.session_state.connected = False
        st.sidebar.error(str(e))


# DISCONNECT
if st.sidebar.button("Disconnect"):
    st.session_state.connected = False
    st.session_state.db_config = None
    st.sidebar.warning("Disconnected")


# STATUS
if st.session_state.connected:
    st.sidebar.success("Database Connected")
else:
    st.sidebar.error("Not Connected")


# HEADER
st.title("SQL Performance Intelligence Dashboard")

st.markdown("""
<div style="
padding:20px;
border-radius:20px;
background: rgba(255,255,255,0.06);
backdrop-filter: blur(14px);
border: 1px solid rgba(255,255,255,0.1);
margin-bottom:25px;
">
<h3>Optimize SQL Performance with Smart Analysis</h3>
<p style="color:#CBD5E1;">
Analyze inefficiencies, benchmark execution speed,
inspect execution plans, and generate optimization insights.
</p>
</div>
""", unsafe_allow_html=True)


# QUERY INPUT
query = st.text_area(
    "SQL Query Workspace",
    height=220,
    value="""
SELECT *
FROM users
WHERE status='active'
ORDER BY created_at
"""
)


# ANALYZE
if st.button("Analyze Query"):

    if not st.session_state.connected:
        st.error("Connect to a database first")

    elif not query.strip():
        st.warning("Enter a SQL query")

    else:

        db = st.session_state.db_config

        # ORIGINAL
        original_issues = analyze_query(query)
        original_score, _ = calculate_score(original_issues)
        original_time = benchmark_query(query, db)

        # OPTIMIZED
        optimized_query = optimize_query(query)
        optimized_issues = analyze_query(optimized_query)
        optimized_score, _ = calculate_score(optimized_issues)
        optimized_time = benchmark_query(optimized_query, db)

        tabs = st.tabs([
            "Overview",
            "Execution Plan",
            "Indexes",
            "Lint Feedback"
        ])


        # TAB 1
        with tabs[0]:

            col1, col2 = st.columns(2)

            with col1:
                fig1 = go.Figure(go.Indicator(
                    mode="gauge+number",
                    value=original_score,
                    title={"text": "Original Health"}
                ))
                st.plotly_chart(fig1, use_container_width=True)

            with col2:
                fig2 = go.Figure(go.Indicator(
                    mode="gauge+number",
                    value=optimized_score,
                    title={"text": "Optimized Health"}
                ))
                st.plotly_chart(fig2, use_container_width=True)

            c1, c2, c3, c4 = st.columns(4)

            c1.metric("Query Score", f"{original_score}/100")
            c2.metric("Optimized", f"{optimized_score}/100")

            c3.metric(
                "Latency",
                f"{original_time} ms" if isinstance(original_time, (int, float)) else "N/A"
            )

            c4.metric(
                "Optimized Latency",
                f"{optimized_time} ms" if isinstance(optimized_time, (int, float)) else "N/A"
            )

            if isinstance(original_time, (int, float)) and isinstance(optimized_time, (int, float)):

                fig = go.Figure()

                fig.add_trace(go.Bar(
                    x=["Original", "Optimized"],
                    y=[original_time, optimized_time]
                ))

                st.plotly_chart(fig, use_container_width=True)

            left, right = st.columns(2)

            with left:
                st.code(format_query(query), language="sql")

            with right:
                st.code(format_query(optimized_query), language="sql")


        # TAB 2
        with tabs[1]:

            plan = get_execution_plan(query, db)

            st.code("\n".join(plan))

            findings = analyze_execution_plan(plan)

            for finding in findings:

                if finding["severity"] == "High":
                    st.error(f"{finding['pattern']} → {finding['message']}")

                elif finding["severity"] == "Medium":
                    st.warning(f"{finding['pattern']} → {finding['message']}")

                else:
                    st.success(f"{finding['pattern']} → {finding['message']}")


        # TAB 3
        with tabs[2]:

            recommendations = recommend_indexes(query)

            if recommendations:
                for rec in recommendations:
                    st.code(rec["sql"], language="sql")
            else:
                st.info("No additional recommendations")


        # TAB 4
        with tabs[3]:

            if "SELECT *" in query.upper():
                st.warning("Avoid SELECT *")

            if "ORDER BY" in query.upper():
                st.info("Consider indexing ORDER BY columns")

            if "EXTRACT(" in query.upper():
                st.warning("Function wrapping may block indexes")


        # SUMMARY
        if isinstance(original_time, (int, float)) and isinstance(optimized_time, (int, float)):

            if original_time > 0:

                improvement = round(
                    ((original_time - optimized_time) / original_time) * 100,
                    2
                )

                st.success(
                    f"Optimization Successful — Performance improved by {improvement}%"
                )