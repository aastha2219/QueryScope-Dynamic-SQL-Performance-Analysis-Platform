from db import get_connection


PLAN_PATTERNS = {
    "Seq Scan": {
        "severity": "High",
        "message": "Sequential scan detected. Database scans entire table."
    },
    "Index Scan": {
        "severity": "Good",
        "message": "Index scan detected. Efficient row access."
    },
    "Nested Loop": {
        "severity": "Medium",
        "message": "Nested loop join may become expensive for large datasets."
    },
    "Hash Join": {
        "severity": "Good",
        "message": "Hash join usually performs well for large joins."
    },
    "Sort": {
        "severity": "Medium",
        "message": "Sorting operation detected. Can increase memory usage."
    },
    "Bitmap Heap Scan": {
        "severity": "Good",
        "message": "Bitmap heap scan indicates partial index optimization."
    }
}


def get_execution_plan(query):
    """
    Fetch execution plan using EXPLAIN ANALYZE
    """

    conn = None
    cur = None

    try:
        conn = get_connection()
        cur = conn.cursor()

        cur.execute(f"EXPLAIN ANALYZE {query}")

        result = cur.fetchall()

        plan = [row[0] for row in result]

        return plan

    except Exception as e:
        return [f"Error: {str(e)}"]

    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()


def analyze_execution_plan(plan):
    """
    Detect performance patterns
    """

    findings = []

    for line in plan:
        for pattern, details in PLAN_PATTERNS.items():

            if pattern in line:
                findings.append({
                    "pattern": pattern,
                    "severity": details["severity"],
                    "message": details["message"]
                })

    return findings
