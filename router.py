"""
Department Router Module.
Routes classified queries to the appropriate department with priority assignment.
"""

from knowledge_base import get_department_info

URGENT_KEYWORDS = [
    "urgent", "emergency", "deadline", "immediate", "asap", "today",
    "tomorrow", "last date", "expiring", "critical", "help me now"
]

PRIORITY_LEVELS = {
    "high": "High - Immediate attention required",
    "medium": "Medium - Standard processing",
    "low": "Low - General inquiry"
}


def determine_priority(query_text, confidence):
    """Determine query priority based on urgency keywords and confidence."""
    query_lower = query_text.lower()

    for keyword in URGENT_KEYWORDS:
        if keyword in query_lower:
            return "high"

    if confidence >= 0.8:
        return "medium"

    return "low"


def route_query(query_text, classification):
    """Route a classified query to the correct department."""
    category = classification["category"]
    confidence = classification["confidence"]

    dept_info = get_department_info(category)
    priority = determine_priority(query_text, confidence)

    return {
        "department": dept_info["department"],
        "contact_email": dept_info["email"],
        "contact_phone": dept_info["phone"],
        "assigned_to": dept_info["assigned_to"],
        "priority": priority,
        "priority_label": PRIORITY_LEVELS[priority],
        "category": category
    }
