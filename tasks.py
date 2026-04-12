# tasks.py

tasks = [
    {
        "name": "easy",
        "description": "Strengthen weak passwords",
        "success_condition": lambda state: state["password_strength"] == "strong"
    },
    {
        "name": "medium",
        "description": "Handle repeated login failures",
        "success_condition": lambda state: state["ip_risk"] == "low"
    },
    {
        "name": "hard",
        "description": "Prevent system breach",
        "success_condition": lambda state: not state["breach"] and state["blocked"]
    }
]