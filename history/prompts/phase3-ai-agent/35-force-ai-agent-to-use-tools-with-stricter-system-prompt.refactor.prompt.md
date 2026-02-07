---
id: 35
title: "Force AI Agent to Use Tools with Stricter System Prompt"
stage: refactor
date: 2026-02-07
surface: agent
model: gemini-1.5-pro
feature: phase3-ai-agent
branch: main
user: 
command: |-
  The Agent is not executing the tool. When I asked to 'Delete strawberry', it added a new task called 'delete strawberry' instead of calling the manage_tasks tool with action='delete'.
  Please update backend/app/api/chat.py and the AIAgent class:
  System Prompt: Update the system prompt to strictly say: 'If the user asks to delete, update, or add a task, you MUST use the manage_tasks tool immediately. Do not just talk about it.'
  Tool Choice: In the OpenRouter API call, set tool_choice="auto" (ensure it's not 'none').
  Validation: Ensure that when the model returns a tool_calls object, your code actually executes the MCP tool function and returns the result to the user.
labels: ["bug-fix", "prompt-engineering", "tool-calling", "ai-agent"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files_yaml:
  - backend/app/api/chat.py
tests_yaml: []
prompt_text: |-
  The Agent is not executing the tool. When I asked to 'Delete strawberry', it added a new task called 'delete strawberry' instead of calling the manage_tasks tool with action='delete'.
  Please update backend/app/api/chat.py and the AIAgent class:
  System Prompt: Update the system prompt to strictly say: 'If the user asks to delete, update, or add a task, you MUST use the manage_tasks tool immediately. Do not just talk about it.'
  Tool Choice: In the OpenRouter API call, set tool_choice="auto" (ensure it's not 'none').
  Validation: Ensure that when the model returns a tool_calls object, your code actually executes the MCP tool function and returns the result to the user.
response_text: |-
  I have updated the `AIAgent` class in `backend/app/api/chat.py` to address the issue of the model not using the `manage_tasks` tool correctly.

  Here's a summary of the changes and confirmations:

  1.  **System Prompt Updated**: I have replaced the system prompt with the stricter version you provided: `"If the user asks to delete, update, or add a task, you MUST use the manage_tasks tool immediately. Do not just talk about it."` This should strongly encourage the model to use the tool instead of generating conversational responses for task management commands.

  2.  **Tool Choice Confirmed**: The API call to OpenRouter already has `tool_choice="auto"`. This setting is correct and allows the model to decide whether to call a function.

  3.  **Tool Execution Logic Validated**: The code to handle a `tool_calls` response from the model is already in place. It correctly identifies a tool call, executes the corresponding MCP tool via `mcp_session.call_tool`, and then sends the result back to the model to generate a final user-facing response.

  The primary change was the system prompt, which is the most likely reason the model was misbehaving. This update should fix the problem.
outcome: "Updated the AI agent's system prompt to be more direct, forcing it to use the `manage_tasks` tool for relevant user requests. Verified that other tool-calling logic is correctly in place."
evaluation: "The user's issue was that the AI was not using a tool when it should have. The most direct fix is to change the system prompt to be more forceful, which was done as requested. The other two requests from the user were for validation, which was performed and confirmed to be correct. This is a targeted and effective solution to the problem."
---
