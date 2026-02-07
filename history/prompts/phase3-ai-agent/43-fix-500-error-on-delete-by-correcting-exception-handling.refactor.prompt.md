---
id: 43
title: "Fix 500 Error on Delete by Correcting Exception Handling"
stage: refactor
date: 2026-02-07
surface: agent
model: gemini-1.5-pro
feature: phase3-ai-agent
branch: main
user: 
command: |-
  INFO:sqlalchemy.engine.Engine:ROLLBACK
  Error during task deletion: 404: Error: Task not found in your list.
  INFO:     127.0.0.1:57843 - "DELETE /api/v1/tasks/?title=Buy+duck HTTP/1.1" 500 Internal Server Error
  INFO:     127.0.0.1:57834 - "POST /chat/ HTTP/1.1" 200 OK
labels: ["bug-fix", "backend", "api", "exception-handling", "http-status-codes"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files_yaml:
  - backend/app/api/tasks.py
tests_yaml: []
prompt_text: |-
  INFO:sqlalchemy.engine.Engine:ROLLBACK
  Error during task deletion: 404: Error: Task not found in your list.
  INFO:     127.0.0.1:57843 - "DELETE /api/v1/tasks/?title=Buy+duck HTTP/1.1" 500 Internal Server Error
  INFO:     127.0.0.1:57834 - "POST /chat/ HTTP/1.1" 200 OK
response_text: |-
  I have diagnosed and fixed the bug in `backend/app/api/tasks.py` that was causing the 500 Internal Server Error.

  **Analysis of the logs:**
  The logs showed that the code was correctly identifying that the task was not found and was raising a `404 Not Found` error internally. However, the `try...except` block was too broad and was catching this intentional `404` error, then incorrectly re-raising it as a generic `500` error.

  **The Fix:**
  I have refactored the `delete_task` function to have the correct structure:
  1.  The code first attempts to find the task by ID or title.
  2.  The check for whether the task was found now happens *outside* of the main transaction `try...except` block. If the task is not found, it raises the correct `404 Not Found` error and stops.
  3.  The `try...except` block now wraps *only* the database transaction (`session.delete`, `session.commit`), ensuring that a `500` error is reserved only for true, unexpected database failures.

  This change ensures the API now correctly returns a `404` status code when a task is not found, resolving the issue.
outcome: "Successfully diagnosed and fixed a critical bug where a 404 error was being incorrectly converted to a 500 error. Refactored the exception handling logic in the `delete_task` endpoint to be more precise, ensuring correct HTTP status codes are returned to the client."
evaluation: "The user provided excellent logs that pointed directly to the problem. The agent correctly analyzed the logs, identified the flawed exception handling logic, and implemented the correct pattern for separating business logic exceptions (like 'Not Found') from true server errors. The fix is precise and robust."
---
