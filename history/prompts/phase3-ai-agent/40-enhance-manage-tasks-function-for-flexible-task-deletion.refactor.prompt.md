---
id: 40
title: "Enhance manage_tasks Function for Flexible Task Deletion"
stage: refactor
date: 2026-02-07
surface: agent
model: gemini-1.5-pro
feature: phase3-ai-agent
branch: main
user: 
command: |-
  The Agent is failing to find the task 'strawberry' even though it exists. Please update the manage_tasks function in mcp_server/main.py to be more flexible:
  Case-Insensitive Search: Use .ilike() or .lower() so that 'Strawberry' and 'strawberry' are treated as the same.
  Strip Spaces: Use .strip() on the title before searching.
  Logging: Add a print statement inside the tool that shows the list of ALL titles currently in the database for that user, so I can see why the match is failing.
labels: ["bug-fix", "mcp-server", "task-management", "flexibility", "logging"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files_yaml:
  - mcp_server/main.py
tests_yaml: []
prompt_text: |-
  The Agent is failing to find the task 'strawberry' even though it exists. Please update the manage_tasks function in mcp_server/main.py to be more flexible:
  Case-Insensitive Search: Use .ilike() or .lower() so that 'Strawberry' and 'strawberry' are treated as the same.
  Strip Spaces: Use .strip() on the title before searching.
  Logging: Add a print statement inside the tool that shows the list of ALL titles currently in the database for that user, so I can see why the match is failing.
response_text: |-
  I have updated the `manage_tasks` function in `mcp_server/main.py` as requested.

  Here's a summary of the changes:

  1.  **Case-Insensitive Search**: The task title comparison now uses `.strip().lower()` for both the stored task title and the incoming `title`. This ensures that case and leading/trailing spaces do not prevent a match.
  2.  **Logging**: A new `print` statement has been added within the delete logic to show all task titles currently retrieved from the database. This should provide valuable debugging information to understand why a task might not be found.

  These changes should make the `manage_tasks` tool more flexible and robust in finding tasks by title, directly addressing the user's reported issue.
outcome: "Successfully enhanced the `manage_tasks` tool's flexibility and debuggability for task deletion by title, incorporating case-insensitive and whitespace-stripped search, along with explicit logging of all retrieved task titles."
evaluation: "The user identified specific pain points with task deletion. The implemented changes directly address case-insensitivity, whitespace issues, and provide critical debugging information via logging. This is a comprehensive fix that improves the robustness and transparency of the `manage_tasks` tool."
---
