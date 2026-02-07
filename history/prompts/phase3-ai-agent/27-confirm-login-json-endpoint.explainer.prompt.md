---
id: 27
title: Confirm login-json endpoint usage
stage: explainer
date: 2026-01-19
surface: agent
model: gemini
feature: phase3-ai-agent
branch: main
user: user
command: None
labels: [auth, explainer, mcp-server]
links:
  spec: specs/phase3-ai-agent/spec.md
  ticket: null
  adr: null
  pr: null
files:
 (none)
tests:
 (none)
---

## Prompt

"My frontend is trying to login via /auth/login-json. Please ensure mcp_server/main.py uses the exact same endpoint to get a token.

"My frontend is trying to login via /auth/login-json. Please ensure mcp_server/main.py uses the exact same endpoint to get a token.

## Response snapshot

I can confirm that `mcp_server/main.py` is already configured to use the `/auth/login-json` endpoint for authentication.

The relevant line of code is:
`AUTH_URL = f"{BACKEND_URL}/auth/login-json"`

This line constructs the full authentication URL using the `BACKEND_URL` and appends `/auth/login-json`.

## Outcome

- ✅ Impact: Confirmed to the user that the requested endpoint is already in use.
- 🧪 Tests: (none)
- 📁 Files: (none)
- 🔁 Next prompts: The user can confirm their understanding or ask further questions.
- 🧠 Reflection: The user's request was a confirmation, which was addressed by pointing to the existing code.

## Evaluation notes (flywheel)

- Failure modes observed: (none)
- Graders run and results (PASS/FAIL): (none)
- Prompt variant (if applicable): null
- Next experiment: (none)
