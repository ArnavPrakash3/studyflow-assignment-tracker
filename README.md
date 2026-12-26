# StudyFlow — Student Assignment & Deadline Tracker

**Developer:** Arnav Sanjeev Prakash  
**Registration Number:** 26BIT0025  
**Domain:** Web Development

## Description
StudyFlow is a student productivity web application for organizing assignments, tracking submission deadlines, and monitoring task completion. Students can add tasks with subjects, due dates, and priority levels, mark tasks as completed, and delete tasks they no longer need.

## Features
- Add assignments with a subject, deadline, and priority.
- View total, pending, completed, and overdue task counts.
- Mark assignments as complete or pending.
- Delete tasks.
- Save task data locally in a JSON file.
- Responsive layout for desktop and mobile screens.

## Tech stack
- Python
- Flask
- HTML5
- CSS3
- JSON

## Run locally
1. Install Python 3.
2. Clone this repository:
   ```bash
   git clone https://github.com/YOUR-GITHUB-USERNAME/studyflow-assignment-tracker.git
   cd studyflow-assignment-tracker
   ```
3. Create and activate a virtual environment (recommended):
   ```bash
   python -m venv .venv
   # macOS/Linux
   source .venv/bin/activate
   # Windows PowerShell
   # .venv\\Scripts\\Activate.ps1
   ```
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Start the app:
   ```bash
   python app.py
   ```
6. Open http://127.0.0.1:5000 in your browser.

## Data storage
Tasks are stored in `tasks.json` in the project folder. This is a lightweight local-storage approach suitable for a beginner project/demo. Do not use it for multiple simultaneous users or production deployment.

## Notes for evaluation
This project demonstrates Flask routing, HTML forms, server-side rendering with Jinja, CRUD-style task operations, JSON file handling, and responsive CSS.

Before submitting, make sure the repository is public and replace the clone URL above with your actual GitHub username/repository URL if needed.
