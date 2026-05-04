# QueryScope  
### Dynamic SQL Performance Analysis Platform

QueryScope is an intelligent SQL optimization platform that analyzes query inefficiencies, benchmarks execution performance, inspects execution plans, and recommends optimizations for PostgreSQL databases.

Built using Python, PostgreSQL, FastAPI-inspired architecture, and Streamlit interactive dashboards.

---

## Features

### Query Analysis
- SQL parsing and formatting
- Anti-pattern detection
- Query linting feedback

### Query Optimization
- Automatic query rewrite suggestions
- Performance score calculation
- Optimization comparison

### Benchmarking Engine
- Real execution-time measurement
- Dynamic PostgreSQL connection support
- Multi-query performance comparison

### Execution Plan Analysis
- EXPLAIN ANALYZE integration
- Sequential scan detection
- Sort operation detection
- Nested loop warnings

### Index Recommendation Engine
- WHERE clause indexing suggestions
- ORDER BY optimization recommendations
- JOIN optimization suggestions

### Interactive Dashboard
- Glassmorphism UI
- Sidebar database connection
- Gauge-based score visualization
- Tabbed analytics dashboard

---

## Tech Stack

**Backend**
- Python
- PostgreSQL
- psycopg2

**SQL Parsing**
- sqlparse
- sqlglot

**Frontend**
- Streamlit
- Plotly

**Deployment Ready**
- Docker compatible

---

## Project Architecture

```text
QueryScope
│
├── app.py
├── db.py
├── analyzer.py
├── optimizer.py
├── benchmark.py
├── scoring.py
├── execution_plan.py
├── index_recommender.py
└── requirements.txt
```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/queryscope.git
cd queryscope
```

---

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

### Run Application

```bash
streamlit run app.py
```

---

## Database Setup

Ensure PostgreSQL is installed and running.

Example test table:

```sql
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    status VARCHAR(20),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

---

## Sample Query

```sql
SELECT *
FROM users
WHERE status='active'
ORDER BY created_at;
```

---

## Key Technical Challenges Solved

- Dynamic database connection management
- Session state persistence in Streamlit
- Query execution benchmarking
- Execution plan interpretation
- Intelligent index recommendation logic

---

## Future Enhancements

- Multi-database support (MySQL / SQLite)
- Schema auto-discovery
- Saved database profiles
- Query optimization history
- AI-powered optimization suggestions

---

## Author

Built by **Aastha Anshu**

B.Tech | Data Analytics & Data Science

---

## License

MIT License