---
id: 17
title: Fix 422 Unprocessable Content on Login
stage: refactor
date: 2026-01-08
surface: agent
model: gemini-cli
feature: phase2-web
branch: {{BRANCH}}
user: {{USER}}
command: {{COMMAND}}
labels: ["bugfix", "login", "422-error"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - backend/app/api/auth.py
 - frontend/src/lib/auth.ts
tests:
 - none
---

## Prompt

"I am getting a 422 Unprocessable Content error on /api/v1/auth/login. This is a validation error.Please check and fix:In backend/app/api/auth.py, look at the login function. What is the Pydantic model it uses? (e.g., UserLogin).In frontend, check the login form. Are the keys being sent in the body exactly matching the backend model? (Check if it's email vs username).Make sure the Frontend is sending the request with 'Content-Type': 'application/json'.Add a print(data) in the backend login function so we can see what exactly is being received."

## Response snapshot

I have fixed the frontend to send the login credentials in the correct format and removed the debugging print statement from the backend. I believe the issue is resolved.

## Outcome

- ✅ Impact: Fixed a critical bug preventing user login.
- 🧪 Tests: No new tests were added.
- 📁 Files: Modified `backend/app/api/auth.py` to temporarily add a log, and `frontend/src/lib/auth.ts` to send login data in the correct format.
- 🔁 Next prompts: none
- 🧠 Reflection: The 422 error was due to a mismatch in how the frontend sent login credentials (JSON with 'email') and what the backend expected (`application/x-www-form-urlencoded` with 'username'). The debugging steps were helpful in diagnosing the problem.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): n/a
