"""
Query Classifier Module.
Classifies student queries into categories using keyword-based scoring.
"""

CATEGORY_KEYWORDS = {
    "Admissions": {
        "high": ["admission", "admit", "apply", "application", "enrollment", "enroll", "entrance exam", "eligibility", "selection", "merit list"],
        "medium": ["seat", "cutoff", "cut-off", "counseling", "counselling", "intake", "vacancy", "registration"],
        "low": ["join", "course", "program", "branch", "stream", "document", "form"]
    },
    "Placement": {
        "high": ["placement", "campus recruitment", "job", "recruit", "hiring", "career", "internship"],
        "medium": ["company", "package", "salary", "offer", "interview", "aptitude", "resume", "cv"],
        "low": ["skill", "training", "workshop", "industry", "corporate"]
    },
    "Academic": {
        "high": ["grade", "marks", "result", "cgpa", "sgpa", "gpa", "attendance", "backlog", "revaluation", "re-evaluation"],
        "medium": ["subject", "elective", "credit", "semester", "syllabus", "assignment", "project", "thesis"],
        "low": ["class", "lecture", "teacher", "faculty", "professor", "study", "timetable", "schedule"]
    },
    "Fees": {
        "high": ["fee", "fees", "payment", "tuition", "scholarship", "financial aid", "refund"],
        "medium": ["challan", "receipt", "installment", "concession", "waiver", "stipend"],
        "low": ["money", "cost", "expense", "pay", "bank", "account"]
    },
    "Hostel": {
        "high": ["hostel", "dormitory", "accommodation", "room allotment", "mess"],
        "medium": ["roommate", "warden", "curfew", "laundry", "wifi"],
        "low": ["stay", "living", "resident", "food", "canteen"]
    },
    "Library": {
        "high": ["library", "book", "e-resource", "journal", "digital library"],
        "medium": ["borrow", "issue", "return", "fine", "overdue", "catalogue"],
        "low": ["read", "research paper", "database", "reference"]
    },
    "Examination": {
        "high": ["exam", "examination", "hall ticket", "admit card", "supplementary", "re-exam"],
        "medium": ["paper", "answer sheet", "invigilation", "malpractice", "question paper"],
        "low": ["test", "quiz", "viva", "practical", "evaluation"]
    }
}

WEIGHT_MAP = {"high": 3, "medium": 2, "low": 1}


def classify_query(query_text):
    """Classify a student query into a category with confidence score."""
    query_lower = query_text.lower()
    scores = {}
    matched = {}

    for category, keyword_groups in CATEGORY_KEYWORDS.items():
        score = 0
        keywords_found = []
        for priority, keywords in keyword_groups.items():
            weight = WEIGHT_MAP[priority]
            for keyword in keywords:
                if keyword in query_lower:
                    score += weight
                    keywords_found.append(keyword)
        if score > 0:
            scores[category] = score
            matched[category] = keywords_found

    if not scores:
        return {
            "category": "General",
            "confidence": 0.3,
            "matched_keywords": [],
            "all_scores": {}
        }

    best_category = max(scores, key=scores.get)
    best_score = scores[best_category]
    total_score = sum(scores.values())
    confidence = round(min(best_score / max(total_score, 1), 1.0), 2)

    # Boost confidence if score is high enough
    if best_score >= 5:
        confidence = max(confidence, 0.9)
    elif best_score >= 3:
        confidence = max(confidence, 0.7)

    return {
        "category": best_category,
        "confidence": confidence,
        "matched_keywords": matched.get(best_category, []),
        "all_scores": scores
    }
