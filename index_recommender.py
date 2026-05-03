import re


def extract_where_columns(query):
    """
    Extract columns from WHERE clause
    Supports:
    column = value
    column > value
    EXTRACT(YEAR FROM column)
    """

    columns = []

    # Normal comparisons
    normal_matches = re.findall(
        r'(\w+)\s*(=|>|<|>=|<=)',
        query,
        re.IGNORECASE
    )

    columns.extend([match[0] for match in normal_matches])

    # EXTRACT(YEAR FROM column)
    extract_matches = re.findall(
        r'EXTRACT\s*\(\s*YEAR\s+FROM\s+(\w+)\s*\)',
        query,
        re.IGNORECASE
    )

    columns.extend(extract_matches)

    return list(set(columns))


def extract_order_columns(query):
    """
    Extract ORDER BY columns
    """

    matches = re.findall(
        r'ORDER BY\s+(\w+)',
        query,
        re.IGNORECASE
    )

    return list(set(matches))


def recommend_indexes(query):

    where_cols = extract_where_columns(query)
    order_cols = extract_order_columns(query)

    recommendations = []

    # Single column indexes
    for col in where_cols:
        recommendations.append({
            "type": "Single Column",
            "sql": f"CREATE INDEX idx_{col} ON users({col});",
            "reason": f"Improves filtering performance on {col}"
        })

    # Composite index
    if len(where_cols) >= 2:
        cols = ", ".join(where_cols)

        recommendations.append({
            "type": "Composite",
            "sql": f"CREATE INDEX idx_composite ON users({cols});",
            "reason": "Optimizes multi-column filtering"
        })

    # ORDER BY indexes
    for col in order_cols:
        recommendations.append({
            "type": "Sorting",
            "sql": f"CREATE INDEX idx_sort_{col} ON users({col});",
            "reason": f"Improves sorting on {col}"
        })

    return recommendations