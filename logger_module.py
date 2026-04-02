"""
CRM-Style Logger Module.
Generates ticket IDs and logs processed queries into the database.
"""

from datetime import datetime
from database import insert_query, get_all_queries


def generate_ticket_id():
    """Generate a unique ticket ID like TKT-20260327-001."""
    date_part = datetime.now().strftime("%Y%m%d")

    existing = get_all_queries()
    today_tickets = [q for q in existing if q["ticket_id"].startswith(f"TKT-{date_part}")]
    seq = len(today_tickets) + 1

    return f"TKT-{date_part}-{seq:03d}"


def log_query(student_name, query_text, classification, routing, response):
    """Log a fully processed query into the database."""
    ticket_id = generate_ticket_id()

    record = {
        "ticket_id": ticket_id,
        "student_name": student_name,
        "query_text": query_text,
        "category": classification["category"],
        "confidence": classification["confidence"],
        "department": routing["department"],
        "assigned_to": routing["assigned_to"],
        "priority": routing["priority"],
        "response_summary": response["primary_answer"][:500],
        "status": "open"
    }

    insert_query(record)

    return {
        "ticket_id": ticket_id,
        **record
    }
