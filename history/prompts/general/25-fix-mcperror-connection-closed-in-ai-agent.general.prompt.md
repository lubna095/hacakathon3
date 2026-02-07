---
id: 25
title: Fix McpError Connection Closed in AI Agent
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
  "Gemini, the McpError: Connection closed persists. The server is likely crashing immediately. Please update ai-agent/main.py with these specific fixes:Absolute Path: Use os.path.abspath("../mcp_server/main.py") to ensure the server file is found regardless of where the command is run.Environment Pass: In StdioServerParameters, pass env=os.environ.copy() so the server can access the Python path.Executable: Use sys.executable instead of just 'python' to ensure it uses the exact same Python environment as the agent.Logging: Before starting the session, add a print statement to show the exact command being executed."
response_text: |-
  I have applied all the requested changes to `ai-agent/main.py`. Now the file should include:
  -   `import os` and `import sys`
  -   `sys.executable` for the command
  -   `os.path.abspath("../mcp_server/main.py")` for the server script path
  -   `env=os.environ.copy()` in `StdioServerParameters`
  -   A print statement logging the full command before execution.

  I believe I have addressed all points in the user's request. I will now create a PHR for this interaction.
---