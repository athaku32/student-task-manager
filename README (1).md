# Student Task Manager API

A RESTful API for managing student tasks, built with Python and Flask.  
Designed as a demonstration of API Design and Architecture for Backend Engineering.

---

## Endpoints

| Method | Endpoint | Purpose |
|--------|----------|---------|
| GET | `/tasks` | Retrieve all tasks (supports `?completed=true/false` filter) |
| GET | `/tasks/{id}` | Retrieve one specific task by ID |
| POST | `/tasks` | Create a new task |
| PATCH | `/tasks/{id}` | Update a task's completion status |
| DELETE | `/tasks/{id}` | Delete a task by ID |

---

## Status Codes

| Code | Meaning |
|------|---------|
| 200 | OK — Successful retrieval or update |
| 201 | Created — New task successfully created |
| 400 | Bad Request — Missing or invalid input |
| 404 | Not Found — Task ID does not exist |

---

## Setup & Run

```bash
pip install flask
python app.py
```

The server runs at `http://localhost:5000`

---

## Example Requests

### GET all tasks
```
GET /tasks
```
**Response (200):**
```json
[
  {
    "id": 1,
    "title": "Finish sprint summary",
    "course": "CSE 485",
    "dueDate": "2026-03-20",
    "completed": false
  }
]
```

---

### POST — Create a task
```
POST /tasks
Content-Type: application/json

{
  "title": "Study for midterm",
  "course": "CSE 360",
  "dueDate": "2026-03-22"
}
```
**Response (201):**
```json
{
  "id": 3,
  "title": "Study for midterm",
  "course": "CSE 360",
  "dueDate": "2026-03-22",
  "completed": false
}
```

---

### PATCH — Mark task as complete
```
PATCH /tasks/1
Content-Type: application/json

{ "completed": true }
```
**Response (200):**
```json
{
  "id": 1,
  "title": "Finish sprint summary",
  "course": "CSE 485",
  "dueDate": "2026-03-20",
  "completed": true
}
```

---

### DELETE — Remove a task
```
DELETE /tasks/1
```
**Response (200):**
```json
{ "message": "Task 1 deleted successfully" }
```

---

### Error — Task not found
```
GET /tasks/999
```
**Response (404):**
```json
{ "error": "Task not found", "id": 999 }
```
