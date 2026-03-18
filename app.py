from flask import Flask, jsonify, request

app = Flask(__name__)

# In-memory task store (simulates a database)
tasks = {
    1: {
        "id": 1,
        "title": "Finish sprint summary",
        "course": "CSE 485",
        "dueDate": "2026-03-20",
        "completed": False
    },
    2: {
        "id": 2,
        "title": "Study for midterm",
        "course": "CSE 360",
        "dueDate": "2026-03-22",
        "completed": False
    }
}

next_id = 3  # Auto-increment counter


# ─── GET /tasks ───────────────────────────────────────────────────────────────
# Retrieve all tasks. Optionally filter by ?completed=true or ?completed=false
@app.route("/tasks", methods=["GET"])
def get_tasks():
    completed_filter = request.args.get("completed")

    result = list(tasks.values())

    if completed_filter is not None:
        is_completed = completed_filter.lower() == "true"
        result = [t for t in result if t["completed"] == is_completed]

    return jsonify(result), 200


# ─── GET /tasks/<id> ──────────────────────────────────────────────────────────
# Retrieve one specific task by ID
@app.route("/tasks/<int:task_id>", methods=["GET"])
def get_task(task_id):
    task = tasks.get(task_id)
    if not task:
        return jsonify({"error": "Task not found", "id": task_id}), 404
    return jsonify(task), 200


# ─── POST /tasks ──────────────────────────────────────────────────────────────
# Create a new task
# Expected body: { "title": str, "course": str, "dueDate": str }
@app.route("/tasks", methods=["POST"])
def create_task():
    global next_id
    data = request.get_json()

    if not data:
        return jsonify({"error": "Request body is required"}), 400

    title = data.get("title")
    course = data.get("course")
    due_date = data.get("dueDate")

    if not title or not course or not due_date:
        return jsonify({
            "error": "Bad Request",
            "message": "Fields 'title', 'course', and 'dueDate' are required"
        }), 400

    new_task = {
        "id": next_id,
        "title": title,
        "course": course,
        "dueDate": due_date,
        "completed": False
    }

    tasks[next_id] = new_task
    next_id += 1

    return jsonify(new_task), 201


# ─── PATCH /tasks/<id> ────────────────────────────────────────────────────────
# Update a task's completion status
# Expected body: { "completed": bool }
@app.route("/tasks/<int:task_id>", methods=["PATCH"])
def update_task(task_id):
    task = tasks.get(task_id)
    if not task:
        return jsonify({"error": "Task not found", "id": task_id}), 404

    data = request.get_json()
    if not data or "completed" not in data:
        return jsonify({
            "error": "Bad Request",
            "message": "Field 'completed' (boolean) is required"
        }), 400

    if not isinstance(data["completed"], bool):
        return jsonify({
            "error": "Bad Request",
            "message": "'completed' must be a boolean (true or false)"
        }), 400

    task["completed"] = data["completed"]
    return jsonify(task), 200


# ─── DELETE /tasks/<id> ───────────────────────────────────────────────────────
# Delete a task by ID
@app.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    task = tasks.pop(task_id, None)
    if not task:
        return jsonify({"error": "Task not found", "id": task_id}), 404

    return jsonify({"message": f"Task {task_id} deleted successfully"}), 200


# ─── Run ──────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    app.run(debug=True)
