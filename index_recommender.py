import re


def recommend_indexes(query):
    """
    Generate index recommendations
    based on query patterns
    """

    recommendations = []

    query_upper = query.upper()

    # WHERE clause columns
    where_match = re.findall(
        r'WHERE\s+([a-zA-Z_][a-zA-Z0-9_]*)',
        query,
        re.IGNORECASE
    )

    # ORDER BY columns
    order_match = re.findall(
        r'ORDER BY\s+([a-zA-Z_][a-zA-Z0-9_]*)',
        query,
        re.IGNORECASE
    )

    # JOIN columns
    join_match = re.findall(
        r'JOIN\s+\w+\s+ON\s+.*?\.([a-zA-Z_][a-zA-Z0-9_]*)',
        query,
        re.IGNORECASE
    )

    for col in where_match:
        recommendations.append({
            "type": "WHERE Optimization",
            "sql": f"CREATE INDEX idx_{col} ON table_name({col});"
        })

    for col in order_match:
        recommendations.append({
            "type": "ORDER BY Optimization",
            "sql": f"CREATE INDEX idx_{col}_sort ON table_name({col});"
        })

    for col in join_match:
        recommendations.append({
            "type": "JOIN Optimization",
            "sql": f"CREATE INDEX idx_{col}_join ON table_name({col});"
        })

    return recommendations