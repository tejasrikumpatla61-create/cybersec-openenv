# grader.py

def grade(env):
    state = env.state()
    score = 0

    # ✅ Good security outcome
    if state["password_strength"] == "strong":
        score += 0.3

    if state["ip_risk"] == "low":
        score += 0.3

    if state["blocked"]:
        score += 0.2

    # ❌ Penalize bad outcomes
    if state["breach"]:
        score -= 0.5

    # Normalize
    return max(0.0, min(score, 1.0))