def calculate_overall(scores):
    values = [int(v) for v in scores.values()]
    return round(sum(values) / max(len(values), 1), 1)


def readiness(overall):
    if overall >= 85:
        return "Add to portfolio", "This is portfolio-ready. Add it, then keep a copy of what made it strong."
    if overall >= 70:
        return "Improve then add", "The idea is good. Improve the weakest two areas before adding it."
    return "Practice again", "Repeat the same task with one clearer concept and simpler layout."


def feedback_from_scores(scores):
    ordered = sorted(scores.items(), key=lambda item: item[1], reverse=True)
    strengths = ", ".join(name.replace("_score", "").title() for name, _ in ordered[:2])
    improvements = ", ".join(name.replace("_score", "").title() for name, _ in ordered[-2:])
    next_action = f"Keep {strengths} strong, then improve {improvements} with one focused revision."
    return strengths, improvements, next_action

