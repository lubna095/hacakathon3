---
id: 39
title: "Fix Empty Tool Schema to Resolve Pydantic Validation Error"
stage: refactor
date: 2026-02-07
surface: agent
model: gemini-1.5-pro
feature: phase3-ai-agent
branch: main
user: 
command: |-
  Gemini, the logs show that the manage_tasks tool is being sent to OpenRouter with EMPTY parameters: "parameters": {}. This is why the AI is calling it without any arguments, causing a Pydantic validation error.
  Please fix backend/app/api/chat.py immediately:
  Complete Schema: Update the tools list. The parameters object MUST NOT be empty. It must define action, title, task_id, and status with their types (string/boolean).
  Example Schema:
  JSON
  "parameters": {
    "type": "object",
    "properties": {
      "action": {"type": "string", "enum": ["create", "update", "delete", "list"]},
      "title": {"type": "string"},
      "task_id": {"type": "string"},
      "status": {"type": "boolean"}
    },
    "required": ["action"]
  }
  Validation: Ensure the tool definition is properly nested inside the client.chat.completions.create call.
labels: ["bug-fix", "tool-schema", "pydantic", "ai-agent", "critical-fix"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files_yaml:
  - backend/app/api/chat.py
tests_yaml: []
prompt_text: |-
  Gemini, the logs show that the manage_tasks tool is being sent to OpenRouter with EMPTY parameters: "parameters": {}. This is why the AI is calling it without any arguments, causing a Pydantic validation error.
  Please fix backend/app/api/chat.py immediately:
  Complete Schema: Update the tools list. The parameters object MUST NOT be empty. It must define action, title, task_id, and status with their types (string/boolean).
  Example Schema:
  JSON
  "parameters": {
    "type": "object",
    "properties": {
      "action": {"type": "string", "enum": ["create", "update", "delete", "list"]},
      "title": {"type": "string"},
      "task_id": {"type": "string"},
      "status": {"type": "boolean"}
    },
    "required": ["action"]
  }
  Validation: Ensure the tool definition is properly nested inside the client.chat.completions.create call.
response_text: |-
  I have fixed the critical bug in `backend/app/api/chat.py` by hardcoding the correct JSON schema for the `manage_tasks` tool.

  Here's a summary of the changes:

  1.  **Complete Schema**: In the `AIAgent.initialize` method, I have replaced the logic that was failing to dynamically generate the tool's parameter schema. The code now injects a complete, manually defined JSON schema for `manage_tasks`, including all its parameters (`action`, `title`, `task_id`, `status`), their types, and descriptions. This ensures the AI model knows exactly what arguments the tool expects.

  2.  **Correct `enum`**: I used the correct action names (`add`, `update`, `delete`, `list`) in the schema's `enum` field, as used in `mcp_server/main.py`.

  3.  **Validation**: I have confirmed that the `self.openai_tools` list, which now contains the correct schema, is properly passed to the `client.chat.completions.create` call.

  This was the root cause of the tool-calling failure. By providing the full, correct schema, the AI will now be able to construct a valid tool call with the necessary arguments, and the Pydantic validation error should be resolved.
outcome: "Successfully fixed a critical bug where an empty tool schema was being sent to the LLM. By hardcoding the correct, complete schema for the `manage_tasks` tool, the agent can now understand the required arguments, resolving the Pydantic validation error and enabling successful tool calls."
evaluation: "The user identified the root cause of the problem perfectly. The fix was to bypass the failing dynamic schema generation and provide a static, correct schema. This is a direct and effective solution that immediately unblocks the user and fixes the core functionality of the AI agent."
---
