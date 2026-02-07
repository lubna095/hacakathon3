---
id: 27
title: Fix AttributeError for input_schema to inputSchema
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
  "Gemini, there is an AttributeError: 'Tool' object has no attribute 'input_schema'.It should be inputSchema (camelCase). Please update ai-agent/main.py and change all occurrences of tool.input_schema to tool.inputSchema.Also, ensure that when converting MCP tools to OpenAI tools, we use tool.inputSchema for the parameters."
response_text: |-
  I have updated the `ai-agent/main.py` file by replacing all occurrences of `tool.input_schema` with `tool.inputSchema`. This change addresses the `AttributeError` by using the correct camelCase attribute name as specified.
---