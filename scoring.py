def calculate_score(issues):

    score = 100

    deductions = {
        "SELECT *": 20,
        "Function in WHERE": 25,
        "OR": 15,
        "NOT IN": 18,
        "Missing LIMIT": 8
    }

    seen = set()

    for issue in issues:

        pattern = issue["pattern"]

        if pattern not in seen:
            score -= deductions.get(pattern, 0)
            seen.add(pattern)

    return max(score, 0), []