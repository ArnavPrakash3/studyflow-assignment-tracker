from flask import Flask, render_template, request, redirect, url_for, flash
from pathlib import Path
from datetime import date
import json
import uuid

app = Flask(__name__)
app.secret_key = "change-this-secret-key"
DATA_FILE = Path(__file__).with_name("tasks.json")

def load_tasks():
    if not DATA_FILE.exists():
        return []
    try:
        return json.loads(DATA_FILE.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return []

def save_tasks(tasks):
    DATA_FILE.write_text(json.dumps(tasks, indent=2), encoding="utf-8")

@app.route("/")
def index():
    tasks = load_tasks()
    today = date.today().isoformat()
    tasks.sort(key=lambda task: (task.get("completed", False), task.get("due_date", "9999-12-31")))
    total = len(tasks)
    completed = sum(1 for task in tasks if task.get("completed"))
    pending = total - completed
    overdue = sum(1 for task in tasks if not task.get("completed") and task.get("due_date", "") and task["due_date"] < today)
    return render_template("index.html", tasks=tasks, total=total, completed=completed,
                           pending=pending, overdue=overdue, today=today)

@app.route("/add", methods=["POST"])
def add_task():
    title = request.form.get("title", "").strip()
    due_date = request.form.get("due_date", "").strip()
    subject = request.form.get("subject", "").strip()
    priority = request.form.get("priority", "Medium")
    if not title or not due_date:
        flash("Please enter a task title and deadline.", "error")
        return redirect(url_for("index"))
    tasks = load_tasks()
    tasks.append({
        "id": uuid.uuid4().hex,
        "title": title,
        "subject": subject or "General",
        "due_date": due_date,
        "priority": priority if priority in ["Low", "Medium", "High"] else "Medium",
        "completed": False
    })
    save_tasks(tasks)
    flash("Task added successfully.", "success")
    return redirect(url_for("index"))

@app.route("/toggle/<task_id>", methods=["POST"])
def toggle_task(task_id):
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = not task.get("completed", False)
            break
    save_tasks(tasks)
    return redirect(url_for("index"))

@app.route("/delete/<task_id>", methods=["POST"])
def delete_task(task_id):
    tasks = [task for task in load_tasks() if task["id"] != task_id]
    save_tasks(tasks)
    flash("Task deleted.", "success")
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
