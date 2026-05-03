import re


def rewrite_select_star(query):
    """
    Replace SELECT * with explicit columns
    """
    pattern = r"SELECT\s+\*"

    replacement = "SELECT id, name, created_at"

    return re.sub(
        pattern,
        replacement,
        query,
        flags=re.IGNORECASE
    )


def rewrite_year_function(query):
    """
    Rewrite:
    WHERE YEAR(created_at)=2025

    To:
    WHERE created_at >= '2025-01-01'
    AND created_at < '2026-01-01'
    """

    pattern = r"YEAR\((\w+)\)\s*=\s*(\d{4})"

    match = re.search(pattern, query, re.IGNORECASE)

    if match:
        column = match.group(1)
        year = match.group(2)

        replacement = (
            f"{column} >= '{year}-01-01' "
            f"AND {column} < '{int(year)+1}-01-01'"
        )

        query = re.sub(
            pattern,
            replacement,
            query,
            flags=re.IGNORECASE
        )

    return query


def rewrite_not_in(query):
    """
    Suggest NOT EXISTS
    """
    return re.sub(
        r"NOT IN",
        "NOT EXISTS",
        query,
        flags=re.IGNORECASE
    )


def rewrite_extract_year(query):

    pattern = r"EXTRACT\(YEAR FROM (\w+)\)\s*=\s*(\d{4})"

    match = re.search(pattern, query, re.IGNORECASE)

    if match:
        column = match.group(1)
        year = match.group(2)

        replacement = (
            f"{column} >= '{year}-01-01' "
            f"AND {column} < '{int(year)+1}-01-01'"
        )

        query = re.sub(
            pattern,
            replacement,
            query,
            flags=re.IGNORECASE
        )

    return query


def optimize_query(query):
    """
    Apply optimization rules
    """

    optimized = query

    optimized = rewrite_select_star(optimized)
    optimized = rewrite_year_function(optimized)
    optimized = rewrite_not_in(optimized)
    optimized = rewrite_extract_year(optimized)

    return optimized
