"""
Database Module.
SQLite setup and helper functions for the query logging system.
"""

import sqlite3
import os
from datetime import datetime

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "university_queries.db")


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Create the queries table if it doesn't exist."""
    conn = get_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS queries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ticket_id TEXT UNIQUE NOT NULL,
            student_name TEXT NOT NULL,
            query_text TEXT NOT NULL,
            category TEXT NOT NULL,
            confidence REAL NOT NULL,
            department TEXT NOT NULL,
            assigned_to TEXT NOT NULL,
            priority TEXT NOT NULL,
            response_summary TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'open',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            resolved_at TIMESTAMP NULL
        )
    """)
    conn.commit()
    conn.close()


def insert_query(record):
    """Insert a new query record."""
    conn = get_connection()
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    conn.execute("""
        INSERT INTO queries (ticket_id, student_name, query_text, category, confidence,
                           department, assigned_to, priority, response_summary, status, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        record["ticket_id"], record["student_name"], record["query_text"],
        record["category"], record["confidence"], record["department"],
        record["assigned_to"], record["priority"], record["response_summary"],
        record["status"], now
    ))
    conn.commit()
    conn.close()


def get_all_queries(status_filter=None):
    """Get all query records, optionally filtered by status."""
    conn = get_connection()
    if status_filter:
        rows = conn.execute(
            "SELECT * FROM queries WHERE status = ? ORDER BY created_at DESC", (status_filter,)
        ).fetchall()
    else:
        rows = conn.execute("SELECT * FROM queries ORDER BY created_at DESC").fetchall()
    conn.close()
    return [dict(row) for row in rows]


def get_query_by_id(query_id):
    """Get a single query record by ID."""
    conn = get_connection()
    row = conn.execute("SELECT * FROM queries WHERE id = ?", (query_id,)).fetchone()
    conn.close()
    return dict(row) if row else None


def update_status(query_id, new_status):
    """Update the status of a query (open/resolved)."""
    conn = get_connection()
    if new_status == "resolved":
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        conn.execute(
            "UPDATE queries SET status = ?, resolved_at = ? WHERE id = ?",
            (new_status, now, query_id)
        )
    else:
        conn.execute(
            "UPDATE queries SET status = ?, resolved_at = NULL WHERE id = ?",
            (new_status, query_id)
        )
    conn.commit()
    conn.close()


def get_stats():
    """Get summary statistics."""
    conn = get_connection()

    total = conn.execute("SELECT COUNT(*) as count FROM queries").fetchone()["count"]

    by_category = conn.execute(
        "SELECT category, COUNT(*) as count FROM queries GROUP BY category ORDER BY count DESC"
    ).fetchall()

    by_status = conn.execute(
        "SELECT status, COUNT(*) as count FROM queries GROUP BY status"
    ).fetchall()

    by_priority = conn.execute(
        "SELECT priority, COUNT(*) as count FROM queries GROUP BY priority"
    ).fetchall()

    conn.close()

    return {
        "total": total,
        "by_category": {row["category"]: row["count"] for row in by_category},
        "by_status": {row["status"]: row["count"] for row in by_status},
        "by_priority": {row["priority"]: row["count"] for row in by_priority}
    }
