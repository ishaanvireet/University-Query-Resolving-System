# University Query Handling System

A full-stack web application that processes student queries end-to-end as part of an institutional workflow. Queries are automatically classified, routed to the correct department, answered with a structured response, and logged into a CRM-style record.

---

## System Design

### Architecture Overview

```
Student submits query
        │
        ▼
┌──────────────────┐
│   CLASSIFIER      │  Keyword-based scoring across 7 categories
│  (classifier.py)  │  Returns: category, confidence, matched keywords
└───────┬──────────┘
        │
        ▼
┌──────────────────┐
│     ROUTER        │  Maps category → department, assigns priority
│   (router.py)     │  Returns: department, contact, priority, assignee
└───────┬──────────┘
        │
        ▼
┌──────────────────┐
│    RESPONDER      │  Pulls relevant FAQs from knowledge base
│  (responder.py)   │  Returns: greeting, answer, related FAQs, next steps
└───────┬──────────┘
        │
        ▼
┌──────────────────┐
│   CRM LOGGER      │  Generates ticket ID, stores record in SQLite
│ (logger_module.py) │  Returns: ticket ID, full log record
└───────┬──────────┘
        │
        ▼
  Result displayed in UI
```

### Decision Logic (Routing Mechanism)

1. **Classification** — The classifier scores the query against weighted keyword lists for each category. Keywords are grouped into high (weight 3), medium (weight 2), and low (weight 1) priority. The category with the highest total score wins. If no keywords match, it falls back to "General".

2. **Priority Assignment** — The router scans for urgency keywords (e.g., "urgent", "deadline", "emergency"). If found → High priority. Otherwise, confidence-based: ≥80% → Medium, below → Low.

3. **Response Generation** — The responder ranks all FAQs in the matched category by word overlap with the query. The top FAQ becomes the primary answer; others are listed as related FAQs.

### Module Structure

| Module | Purpose |
|---|---|
| `app.py` | Flask application entry point, API routes |
| `config.py` | Application configuration |
| `classifier.py` | Query classification (keyword scoring) |
| `router.py` | Department routing and priority assignment |
| `responder.py` | Structured response generation |
| `knowledge_base.py` | Static knowledge base (departments, FAQs) |
| `database.py` | SQLite database setup and CRUD operations |
| `logger_module.py` | CRM-style ticket logging |
| `templates/index.html` | Single-page frontend UI |
| `static/style.css` | Styling |
| `static/app.js` | Frontend logic |

### Supported Categories

| Category | Department | FAQs | Sample Keywords |
|---|---|---|---|
| Admissions | Admissions Office | 35 | admission, apply, enrollment, entrance exam, eligibility, CUET, lateral entry, NRI, sports quota |
| Placement | Training & Placement Cell | 35 | placement, job, internship, career, package, resume, PPO, recruiter, aptitude |
| Academic | Academic Affairs Office | 37 | grade, marks, attendance, backlog, CGPA, elective, transcript, probation, branch change |
| Fees | Finance & Accounts | 4 | fee, payment, scholarship, refund |
| Hostel | Hostel Administration | 3 | hostel, accommodation, mess, room |
| Library | Central Library | 3 | library, book, journal, e-resource |
| Examination | Examination Cell | 3 | exam, hall ticket, supplementary |
| General | Student Help Desk | 2 | (fallback for unmatched queries) |

**Total: 122 FAQs** across all categories.

---

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/` | Serve the web UI |
| `POST` | `/api/query` | Process a query end-to-end |
| `GET` | `/api/logs` | Get all logged queries (optional `?status=open/resolved`) |
| `PATCH` | `/api/logs/<id>` | Update query status (open ↔ resolved) |
| `GET` | `/api/stats` | Get summary statistics |

### Sample API Request

```json
POST /api/query
{
  "student_name": "Rahul Sharma",
  "query_text": "How do I apply for admission to B.Tech?"
}
```

### Sample API Response

```json
{
  "ticket_id": "TKT-20260327-001",
  "classification": {
    "category": "Admissions",
    "confidence": 1.0,
    "matched_keywords": ["admission", "apply"]
  },
  "routing": {
    "department": "Admissions Office",
    "assigned_to": "Dr. Priya Sharma",
    "priority": "medium"
  },
  "response": {
    "greeting": "Thank you for your admissions-related query...",
    "primary_answer": "Visit the university admissions portal...",
    "related_faqs": [...],
    "next_steps": [...]
  }
}
```

---

## Setup & Running

### Prerequisites
- Python 3.8+

### Installation

```bash
pip install -r requirements.txt
```

### Run the Application

```bash
python app.py
```

Open **http://127.0.0.1:5000** in your browser.

---

## Knowledge Base

The knowledge base is a **static Python dictionary** stored in `knowledge_base.py` (not in the database). It contains 122 FAQs across 8 categories.

### Coverage Highlights

**Admissions (35 FAQs)** — application process, eligibility (B.Tech, MBA, M.Tech, Ph.D, B.Ed), entrance exams (JEE, CUET, GATE, UGC-NET), documents, deadlines, merit list, counseling, lateral entry, NRI admission, international students, sports quota, reservations (SC/ST/OBC/EWS/PwD), branch change, distance learning, gap year policy, waiting list, admission cancellation/deferral, anti-ragging.

**Placement (35 FAQs)** — placement season, registration, eligibility (CGPA, backlogs), company categories (A/B/C), average/highest packages, top recruiters (CSE, ECE, MBA), placement process (PPT, aptitude, GD, interview), resume preparation, internships (2nd/3rd/final year), PPOs, off-campus support, PSU recruitment, certifications, soft skills workshops, dress code, startup incubation, opt-out process, statistics verification.

**Academic (37 FAQs)** — CGPA calculation, grading system, attendance requirements, re-evaluation, supplementary exams, grade improvement, academic probation, transcripts, course registration, electives, course dropping, faculty advisor, branch change, minor/dual degree, exam pattern, exam accommodations, attendance condonation, project guide allocation, semester exchange, late submission policy, LMS access, remedial classes, grievance process, course load limits, summer term, bonafide certificate, plagiarism policy, auditing courses, detention policy, research assistantship, project viva, degree/provisional certificate.

### Storage

- **Knowledge base** → `knowledge_base.py` (in-memory Python dict, edit file to update)
- **Query logs/tickets** → `university_queries.db` (SQLite, auto-created on startup, safe to delete anytime)

---

## Tech Stack

- **Backend:** Python, Flask
- **Database:** SQLite
- **Frontend:** HTML, CSS, JavaScript (vanilla, no frameworks)

---

## Status Tracking

Each query gets a unique ticket ID (format: `TKT-YYYYMMDD-NNN`) and starts with status **Open**. Staff can toggle queries to **Resolved** from the Query Logs tab. Resolved timestamps are recorded automatically using local system time.
