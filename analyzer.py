import sqlparse
import re


ANTI_PATTERNS = {
    "SELECT *": {
        "message": "Avoid SELECT *. Specify only required columns.",
        "severity": "High"
    },
    "NOT IN": {
        "message": "Consider using NOT EXISTS for better performance.",
        "severity": "Medium"
    },
    "OR": {
        "message": "OR conditions may prevent index usage.",
        "severity": "Medium"
    }
}


def format_query(query):
    """
    Beautify SQL query
    """
    return sqlparse.format(
        query,
        reindent=True,
        keyword_case='upper'
    )


def detect_function_in_where(query):
    """
    Detect functions used in WHERE clause
    Example:
    WHERE YEAR(date)=2025
    """
    pattern = r'WHERE\s+\w+\('
    return re.search(pattern, query, re.IGNORECASE)


def detect_missing_limit(query):
    """
    Detect SELECT queries without LIMIT
    """
    if query.strip().upper().startswith("SELECT"):
        return "LIMIT" not in query.upper()
    return False


def analyze_query(query):
    issues = []

    # Detect basic anti-patterns
    for pattern, details in ANTI_PATTERNS.items():
        if pattern.lower() in query.lower():
            issues.append({
                "pattern": pattern,
                "message": details["message"],
                "severity": details["severity"]
            })

    # Function in WHERE
    if detect_function_in_where(query):
        issues.append({
            "pattern": "Function in WHERE",
            "message": "Functions in WHERE can block index usage.",
            "severity": "High"
        })

    # Missing LIMIT
    if detect_missing_limit(query):
        issues.append({
            "pattern": "Missing LIMIT",
            "message": "Consider LIMIT for large result sets.",
            "severity": "Low"
        })

    return issues
