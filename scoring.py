def calculate_score(issues):
    """
    Calculate query performance score
    out of 100
    """

    score = 100

    deductions = {
        "SELECT *": 20,
        "Function in WHERE": 25,
        "OR": 15,
        "NOT IN": 18,
        "Missing LIMIT": 8
    }

    breakdown = []

    for issue in issues:
        pattern = issue["pattern"]

        if pattern in deductions:
            deduction = deductions[pattern]
            score -= deduction

            breakdown.append({
                "issue": pattern,
                "deduction": deduction
            })

    score = max(score, 0)

    return score, breakdown


def score_label(score):
    """
    Convert numeric score to label
    """

    if score >= 85:
        return "Excellent"

    elif score >= 70:
        return "Good"

    elif score >= 50:
        return "Needs Optimization"

    else:
        return "Poor"
