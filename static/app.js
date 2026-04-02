/* University Query Handling System - Frontend Logic */

document.addEventListener("DOMContentLoaded", () => {
    initTabs();
    loadLogs();
    loadStats();
});

/* ===== Tab Navigation ===== */
function initTabs() {
    document.querySelectorAll(".tab-btn").forEach(btn => {
        btn.addEventListener("click", () => {
            document.querySelectorAll(".tab-btn").forEach(b => b.classList.remove("active"));
            document.querySelectorAll(".tab-content").forEach(c => c.classList.remove("active"));
            btn.classList.add("active");
            document.getElementById(btn.dataset.tab).classList.add("active");

            if (btn.dataset.tab === "logs-tab") loadLogs();
            if (btn.dataset.tab === "stats-tab") loadStats();
        });
    });
}

/* ===== Submit Query ===== */
async function submitQuery() {
    const nameInput = document.getElementById("student-name");
    const queryInput = document.getElementById("query-text");
    const submitBtn = document.getElementById("submit-btn");

    const studentName = nameInput.value.trim();
    const queryText = queryInput.value.trim();

    if (!studentName || !queryText) {
        alert("Please enter both your name and query.");
        return;
    }

    // Show loading
    submitBtn.disabled = true;
    submitBtn.innerHTML = '<span class="spinner"></span> Processing...';

    try {
        const res = await fetch("/api/query", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ student_name: studentName, query_text: queryText })
        });
        const data = await res.json();

        if (res.ok) {
            displayResult(data);
            nameInput.value = "";
            queryInput.value = "";
        } else {
            alert(data.error || "Something went wrong.");
        }
    } catch (err) {
        alert("Network error. Please try again.");
    } finally {
        submitBtn.disabled = false;
        submitBtn.innerHTML = 'Submit Query';
    }
}

/* ===== Display Result ===== */
function displayResult(data) {
    const section = document.getElementById("result-section");
    section.classList.add("visible");

    // Ticket Banner
    document.getElementById("res-ticket-id").textContent = data.ticket_id;
    document.getElementById("res-ticket-status").textContent = "OPEN";

    // Classification
    document.getElementById("res-category").textContent = data.classification.category;
    document.getElementById("res-confidence").textContent = (data.classification.confidence * 100).toFixed(0) + "%";
    document.getElementById("res-keywords").textContent = data.classification.matched_keywords.join(", ") || "N/A";

    // Routing
    document.getElementById("res-department").textContent = data.routing.department;
    document.getElementById("res-assigned").textContent = data.routing.assigned_to;
    document.getElementById("res-email").textContent = data.routing.contact_email;
    document.getElementById("res-phone").textContent = data.routing.contact_phone;

    const priorityEl = document.getElementById("res-priority");
    priorityEl.textContent = data.routing.priority.toUpperCase();
    priorityEl.className = "badge";
    if (data.routing.priority === "high") priorityEl.classList.add("badge-red");
    else if (data.routing.priority === "medium") priorityEl.classList.add("badge-yellow");
    else priorityEl.classList.add("badge-gray");

    // Response
    document.getElementById("res-greeting").textContent = data.response.greeting;
    document.getElementById("res-answer").textContent = data.response.primary_answer;

    // Related FAQs
    const faqContainer = document.getElementById("res-faqs");
    faqContainer.innerHTML = "";
    if (data.response.related_faqs && data.response.related_faqs.length > 0) {
        data.response.related_faqs.forEach(faq => {
            faqContainer.innerHTML += `
                <div class="faq-item">
                    <div class="faq-q">Q: ${escapeHtml(faq.question)}</div>
                    <div class="faq-a">${escapeHtml(faq.answer)}</div>
                </div>`;
        });
    } else {
        faqContainer.innerHTML = '<p style="color: var(--text-light); font-size:0.88rem;">No additional FAQs for this query.</p>';
    }

    // Next Steps
    const stepsList = document.getElementById("res-steps");
    stepsList.innerHTML = "";
    data.response.next_steps.forEach(step => {
        const li = document.createElement("li");
        li.textContent = step;
        stepsList.appendChild(li);
    });

    // Scroll to result
    section.scrollIntoView({ behavior: "smooth", block: "start" });
}

/* ===== Load Logs ===== */
async function loadLogs(statusFilter) {
    const tbody = document.getElementById("logs-body");
    const url = statusFilter ? `/api/logs?status=${statusFilter}` : "/api/logs";

    try {
        const res = await fetch(url);
        const logs = await res.json();

        if (logs.length === 0) {
            tbody.innerHTML = `
                <tr><td colspan="8" class="empty-state">
                    <div class="icon">&#128203;</div>
                    <p>No queries logged yet. Submit a query to get started!</p>
                </td></tr>`;
            return;
        }

        tbody.innerHTML = logs.map(log => `
            <tr>
                <td><strong>${escapeHtml(log.ticket_id)}</strong></td>
                <td>${escapeHtml(log.student_name)}</td>
                <td title="${escapeHtml(log.query_text)}">${escapeHtml(truncate(log.query_text, 40))}</td>
                <td><span class="badge badge-blue">${escapeHtml(log.category)}</span></td>
                <td>${escapeHtml(log.department)}</td>
                <td><span class="badge ${log.priority === 'high' ? 'badge-red' : log.priority === 'medium' ? 'badge-yellow' : 'badge-gray'}">${log.priority.toUpperCase()}</span></td>
                <td>
                    <button class="status-toggle ${log.status === 'open' ? 'status-open' : 'status-resolved'}"
                            onclick="toggleStatus(${log.id}, '${log.status}')">
                        ${log.status === 'open' ? 'OPEN' : 'RESOLVED'}
                    </button>
                </td>
                <td>${formatDate(log.created_at)}</td>
            </tr>
        `).join("");
    } catch {
        tbody.innerHTML = '<tr><td colspan="8" class="empty-state">Error loading logs.</td></tr>';
    }
}

/* ===== Toggle Status ===== */
async function toggleStatus(id, currentStatus) {
    const newStatus = currentStatus === "open" ? "resolved" : "open";
    try {
        await fetch(`/api/logs/${id}`, {
            method: "PATCH",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ status: newStatus })
        });
        loadLogs(getActiveFilter());
        loadStats();
    } catch {
        alert("Failed to update status.");
    }
}

/* ===== Load Stats ===== */
async function loadStats() {
    try {
        const res = await fetch("/api/stats");
        const stats = await res.json();

        document.getElementById("stat-total").textContent = stats.total;
        document.getElementById("stat-open").textContent = stats.by_status.open || 0;
        document.getElementById("stat-resolved").textContent = stats.by_status.resolved || 0;

        // Category breakdown
        const catContainer = document.getElementById("stats-categories");
        catContainer.innerHTML = "";
        if (Object.keys(stats.by_category).length === 0) {
            catContainer.innerHTML = '<p class="empty-state">No data yet.</p>';
        } else {
            const maxCount = Math.max(...Object.values(stats.by_category));
            for (const [cat, count] of Object.entries(stats.by_category)) {
                const pct = maxCount > 0 ? (count / maxCount * 100) : 0;
                catContainer.innerHTML += `
                    <div style="margin-bottom:10px;">
                        <div style="display:flex;justify-content:space-between;font-size:0.88rem;margin-bottom:4px;">
                            <span>${escapeHtml(cat)}</span>
                            <span style="font-weight:600;">${count}</span>
                        </div>
                        <div style="background:#e2e8f0;border-radius:4px;height:8px;overflow:hidden;">
                            <div style="background:var(--primary);height:100%;width:${pct}%;border-radius:4px;transition:width 0.3s;"></div>
                        </div>
                    </div>`;
            }
        }
    } catch {
        document.getElementById("stat-total").textContent = "-";
    }
}

/* ===== Filter Logs ===== */
function filterLogs(status, btn) {
    document.querySelectorAll(".filter-btn").forEach(b => b.classList.remove("active"));
    btn.classList.add("active");
    loadLogs(status || undefined);
}

function getActiveFilter() {
    const activeBtn = document.querySelector(".filter-btn.active");
    return activeBtn ? activeBtn.dataset.status || undefined : undefined;
}

/* ===== Helpers ===== */
function escapeHtml(text) {
    const div = document.createElement("div");
    div.textContent = text;
    return div.innerHTML;
}

function truncate(str, len) {
    return str.length > len ? str.substring(0, len) + "..." : str;
}

function formatDate(dateStr) {
    if (!dateStr) return "-";
    const d = new Date(dateStr);
    return d.toLocaleDateString("en-IN", { day: "2-digit", month: "short", year: "numeric" }) +
           " " + d.toLocaleTimeString("en-IN", { hour: "2-digit", minute: "2-digit" });
}
