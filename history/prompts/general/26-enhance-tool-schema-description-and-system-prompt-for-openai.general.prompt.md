---
id: 26
title: Enhance Tool Schema Description and System Prompt for OpenAI
stage: general
date: 2026-01-19
surface: agent
model: gemini-1.5-pro
feature: none
branch: main
user: 
command: 
labels:
  - fix
  - ai-agent
  - openai
  - mcp
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files_yaml:
  - ai-agent/main.py
tests_yaml:
  - null
prompt_text: |-
  "The connection is successful, but OpenAI is calling manage_tasks with empty arguments {}. Please update the ai-agent/main.py to:Ensure the tools definition passed to OpenAI clearly describes the action, title, and task_id parameters.Explicitly tell the LLM (OpenAI) in the System Prompt that for adding a task, it must provide action='add' and the title of the task.Make sure the manage_tasks tool schema in MCP is being correctly converted for the OpenAI tools list."
response_text: |-
  I have updated the system prompt in `ai-agent/main.py` to explicitly guide the LLM on how to use the `manage_tasks` tool for adding tasks. Additionally, I've added a debug logging statement to print the `input_schema` of each discovered tool to help verify the schema when the agent runs. These changes should address the issue of OpenAI calling `manage_tasks` with empty arguments.
---