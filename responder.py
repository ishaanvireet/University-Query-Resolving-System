"""
Response Generator Module.
Generates structured responses using the knowledge base.
"""

from knowledge_base import get_faqs, get_response_template, get_department_info


def find_relevant_faqs(query_text, category, max_faqs=3):
    """Find the most relevant FAQs for a query."""
    faqs = get_faqs(category)
    query_lower = query_text.lower()

    scored_faqs = []
    for faq in faqs:
        score = 0
        faq_text = (faq["question"] + " " + faq["answer"]).lower()
        query_words = query_lower.split()
        for word in query_words:
            if len(word) > 3 and word in faq_text:
                score += 1
        scored_faqs.append((score, faq))

    scored_faqs.sort(key=lambda x: x[0], reverse=True)
    return [faq for _, faq in scored_faqs[:max_faqs]]


def generate_response(query_text, classification, routing):
    """Generate a structured response for the student query."""
    category = classification["category"]
    dept_info = get_department_info(category)
    template = get_response_template(category)
    relevant_faqs = find_relevant_faqs(query_text, category)

    # Build the main answer from the most relevant FAQ
    if relevant_faqs:
        primary_answer = relevant_faqs[0]["answer"]
        other_faqs = relevant_faqs[1:]
    else:
        primary_answer = "We have received your query and will get back to you shortly with a detailed response."
        other_faqs = []

    response = {
        "greeting": template,
        "primary_answer": primary_answer,
        "related_faqs": [
            {"question": faq["question"], "answer": faq["answer"]}
            for faq in other_faqs
        ],
        "next_steps": _get_next_steps(category, routing["priority"]),
        "contact_info": {
            "department": dept_info["department"],
            "email": dept_info["email"],
            "phone": dept_info["phone"],
            "assigned_to": dept_info["assigned_to"]
        }
    }

    return response


def _get_next_steps(category, priority):
    """Generate next steps based on category and priority."""
    steps = []

    if priority == "high":
        steps.append("Your query has been marked as HIGH PRIORITY and will be addressed within 24 hours.")

    category_steps = {
        "Admissions": [
            "Visit the admissions portal for real-time application status.",
            "Keep your application number handy for future reference."
        ],
        "Placement": [
            "Ensure your placement portal profile is complete and up to date.",
            "Check the placement calendar regularly for upcoming drives."
        ],
        "Academic": [
            "Contact your faculty advisor for personalized academic guidance.",
            "Check the student portal for the latest academic updates."
        ],
        "Fees": [
            "Keep payment receipts for your records.",
            "Check the fee portal for pending dues and deadlines."
        ],
        "Hostel": [
            "Contact the hostel warden for immediate accommodation issues.",
            "Check the hostel notice board for important announcements."
        ],
        "Library": [
            "Visit the library help desk for hands-on assistance.",
            "Check your library account for due dates and fines."
        ],
        "Examination": [
            "Download your hall ticket from the student portal before the exam.",
            "Review the exam guidelines and seating arrangement."
        ],
        "General": [
            "Visit the Student Help Desk (Admin Block) for in-person assistance.",
            "You can also reach us via live chat on the university website."
        ]
    }

    steps.extend(category_steps.get(category, category_steps["General"]))
    steps.append("If you need further assistance, feel free to reply to this ticket or contact us directly.")

    return steps
