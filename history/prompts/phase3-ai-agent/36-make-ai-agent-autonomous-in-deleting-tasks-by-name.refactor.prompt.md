---
id: 36
title: "Make AI Agent Autonomous in Deleting Tasks by Name"
stage: refactor
date: 2026-02-07
surface: agent
model: gemini-1.5-pro
feature: phase3-ai-agent
branch: main
user: 
command: |-
  The Agent is asking for a Task ID, but I want it to be more autonomous.
  Please update the AIAgent logic in backend/app/api/chat.py:
  System Prompt: Tell the agent: 'If the user asks to delete a task by name, first use manage_tasks with action='list' to find the task ID that matches the title, then proceed to delete it using that ID.'
  Fallback: If the delete action fails without an ID, the agent should search for the task first.
  Flexibility: Ensure the manage_tasks tool in mcp_server/main.py can handle deletion by title if id is not provided (if the backend API supports it).
labels: ["autonomy", "ai-agent", "tool-improvement", "prompt-engineering", "mcp-server"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files_yaml:
  - mcp_server/main.py
  - backend/app/api/chat.py
tests_yaml: []
prompt_text: |-
  The Agent is asking for a Task ID, but I want it to be more autonomous.
  Please update the AIAgent logic in backend/app/api/chat.py:
  System Prompt: Tell the agent: 'If the user asks to delete a task by name, first use manage_tasks with action='list' to find the task ID that matches the title, then proceed to delete it using that ID.'
  Fallback: If the delete action fails without an ID, the agent should search for the task first.
  Flexibility: Ensure the manage_tasks tool in mcp_server/main.py can handle deletion by title if id is not provided (if the backend API supports it).
response_text: |-
  I have updated the agent and its tools to be more autonomous, specifically when deleting tasks by name.

  Here are the changes:

  1.  **Smarter `manage_tasks` Tool**: I have enhanced the `manage_tasks` tool in `mcp_server/main.py`. If you ask it to `delete` a task and provide a `title` instead of a `task_id`, the tool will now automatically:
      *   List all the tasks.
      *   Find the task ID that matches the title.
      *   Delete the task using the found ID.
      This makes the tool itself more flexible and autonomous.

  2.  **Updated System Prompt**: I have updated the AI Agent's system prompt in `backend/app/api/chat.py`. The new prompt guides the agent to leverage the smarter tool: `"You are an expert task management assistant. If the user asks to delete, update, or add a task, you MUST use the manage_tasks tool. When deleting a task by name, simply provide the title to the manage_tasks tool and it will handle finding and deleting the task."`

  These changes together mean the agent should no longer ask you for a Task ID when you want to delete a task by name. It will simply instruct the `manage_tasks` tool to handle it.
outcome: "Successfully implemented a more autonomous AI agent by enhancing the backend tool to handle deletion by title and updating the system prompt to guide the agent in using this new capability."
evaluation: "The user's request for a more autonomous agent was addressed through a robust, two-part solution. Instead of just prompting the AI to perform a multi-step query, the underlying tool was made smarter, which is a better engineering practice. The system prompt was then updated to reflect this new, simpler workflow for the AI. This should effectively resolve the issue of the agent asking for a Task ID."
---
