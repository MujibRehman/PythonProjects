def calculate_average(scores):
    """
    Calculate average from a list of numbers.
    """
    return round(sum(scores) / len(scores), 2)


def calculate_grade(avg_score):
    """
    Return grade based on average score.
    """
    if avg_score >= 85:
        return "A"
    elif avg_score >= 70:
        return "B"
    elif avg_score >= 60:
        return "C"
    else:
        return "D"
