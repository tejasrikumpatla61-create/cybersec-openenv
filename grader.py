# grader.py
# Grading logic for cybersec-openenv
def grade(env):
    score = 0

    state = env.state()

    if state["password_strength"] == "strong":
        score += 0.3

    if state["failed_attempts"] > 3:
        score += 0.3

    if state["ip_risk"] == "high":
        score += 0.4

    return min(score, 1.0)