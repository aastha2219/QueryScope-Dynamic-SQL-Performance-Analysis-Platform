from db import get_connection


def get_execution_plan(query, db_config):
    """
    Fetch execution plan dynamically
    using user-provided database config
    """

    try:
        conn = get_connection(db_config)
        cur = conn.cursor()

        explain_query = f"EXPLAIN ANALYZE {query}"

        cur.execute(explain_query)

        plan = cur.fetchall()

        cur.close()
        conn.close()

        return [row[0] for row in plan]

    except Exception as e:
        return [f"Error: {str(e)}"]


def analyze_execution_plan(plan):
    """
    Analyze execution plan for common performance issues
    """

    findings = []

    for line in plan:

        if "Seq Scan" in line:
            findings.append({
                "severity": "High",
                "pattern": "Sequential Scan",
                "message": "Full table scan detected. Consider indexing."
            })

        elif "Sort" in line:
            findings.append({
                "severity": "Medium",
                "pattern": "Sort Operation",
                "message": "Sorting operation detected. Index ORDER BY columns."
            })

        elif "Nested Loop" in line:
            findings.append({
                "severity": "Medium",
                "pattern": "Nested Loop",
                "message": "Nested loop join may be expensive on large datasets."
            })

        elif "Index Scan" in line:
            findings.append({
                "severity": "Low",
                "pattern": "Index Scan",
                "message": "Efficient index usage detected."
            })

    if not findings:
        findings.append({
            "severity": "Low",
            "pattern": "No Critical Issues",
            "message": "Execution plan appears efficient."
        })

    return findings