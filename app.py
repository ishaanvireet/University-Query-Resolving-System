"""
University Query Handling System - Flask Application.
Main entry point with all API routes.
"""

from flask import Flask, render_template, request, jsonify
from config import Config
from database import init_db, get_all_queries, get_query_by_id, update_status, get_stats
from classifier import classify_query
from router import route_query
from responder import generate_response
from logger_module import log_query

app = Flask(__name__)
app.config.from_object(Config)

# Initialize database on startup
init_db()


@app.route("/")
def index():
    """Serve the main UI."""
    return render_template("index.html")


@app.route("/api/query", methods=["POST"])
def process_query():
    """Process a student query end-to-end."""
    data = request.get_json()

    student_name = data.get("student_name", "").strip()
    query_text = data.get("query_text", "").strip()

    if not student_name or not query_text:
        return jsonify({"error": "Student name and query text are required."}), 400

    # Step 1: Classify
    classification = classify_query(query_text)

    # Step 2: Route
    routing = route_query(query_text, classification)

    # Step 3: Generate response
    response = generate_response(query_text, classification, routing)

    # Step 4: Log to CRM
    log_record = log_query(student_name, query_text, classification, routing, response)

    return jsonify({
        "ticket_id": log_record["ticket_id"],
        "classification": classification,
        "routing": routing,
        "response": response,
        "log": log_record
    })


@app.route("/api/logs", methods=["GET"])
def get_logs():
    """Get all logged queries with optional status filter."""
    status = request.args.get("status")
    queries = get_all_queries(status_filter=status)
    return jsonify(queries)


@app.route("/api/logs/<int:query_id>", methods=["PATCH"])
def update_query_status(query_id):
    """Update the status of a query."""
    data = request.get_json()
    new_status = data.get("status")

    if new_status not in ("open", "resolved"):
        return jsonify({"error": "Status must be 'open' or 'resolved'."}), 400

    query = get_query_by_id(query_id)
    if not query:
        return jsonify({"error": "Query not found."}), 404

    update_status(query_id, new_status)
    return jsonify({"message": f"Status updated to {new_status}.", "id": query_id, "status": new_status})


@app.route("/api/stats", methods=["GET"])
def get_statistics():
    """Get summary statistics."""
    stats = get_stats()
    return jsonify(stats)


if __name__ == "__main__":
    print("=" * 60)
    print("  University Query Handling System")
    print("  Running at http://127.0.0.1:5000")
    print("=" * 60)
    app.run(host=Config.HOST, port=Config.PORT, debug=Config.DEBUG)
