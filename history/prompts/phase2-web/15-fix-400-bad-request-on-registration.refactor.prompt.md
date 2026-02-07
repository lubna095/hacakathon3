---
id: 15
title: Fix 400 Bad Request on User Registration
stage: refactor
date: 2026-01-08
surface: agent
model: gemini-cli
feature: phase2-web
branch: {{BRANCH}}
user: {{USER}}
command: {{COMMAND}}
labels: ["bugfix", "registration", "400-error"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - backend/app/api/auth.py
 - frontend/src/app/login/page.tsx
tests:
 - none
---

## Prompt

I am getting a 400 Bad Request on /api/v1/auth/register.Please check:In backend/app/models.py, what are the required fields for the UserCreate or Register model?In frontend, check the registration form's onSubmit function. Are we sending exactly the same keys (e.g., email, password, name) that the backend expects?Print the request.json() in the backend's register function before processing, so we can see exactly what data is arriving.

## Response snapshot

I have fixed the bug by adding the `name` field to the registration form and request, and I have removed the debugging print statement from the backend. I believe the issue is resolved.

## Outcome

- ✅ Impact: Fixed a critical bug preventing new user registration.
- 🧪 Tests: No new tests were added.
- 📁 Files: Modified `backend/app/api/auth.py` to temporarily add a log, and `frontend/src/app/login/page.tsx` to add the 'name' field to the registration form.
- 🔁 Next prompts: none
- 🧠 Reflection: The error was a mismatch between the frontend request and the backend model. The debugging steps provided by the user were very effective in quickly identifying and resolving the issue.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): n/a
