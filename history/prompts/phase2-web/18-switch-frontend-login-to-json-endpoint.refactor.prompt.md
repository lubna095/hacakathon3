---
id: 18
title: Switch Frontend Login to JSON Endpoint
stage: refactor
date: 2026-01-08
surface: agent
model: gemini-cli
feature: phase2-web
branch: {{BRANCH}}
user: {{USER}}
command: {{COMMAND}}
labels: ["refactor", "api-communication", "login"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - frontend/src/lib/auth.ts
tests:
 - none
---

## Prompt

"The login is failing with a 422 error because the default /login route expects Form Data (OAuth2 standard), but our Frontend is sending JSON.Please fix this:In the Frontend's login service/function, change the API endpoint from /api/v1/auth/login to /api/v1/auth/login-json.Ensure the JSON keys being sent are username and password (as defined in our LoginRequest model).If the user wants to use email for login, make sure the Frontend sends the email value inside the username key."

## Response snapshot

I have successfully modified `frontend/src/lib/auth.ts` to use the `/api/v1/auth/login-json` endpoint and send the credentials as a JSON object with `username` and `password` fields. This should resolve the 422 error related to validation, as the frontend request now aligns with the `LoginRequest` Pydantic model in the backend.

## Outcome

- ✅ Impact: Corrected the frontend login mechanism to use the JSON-based login endpoint, resolving 422 validation errors.
- 🧪 Tests: No new tests were added.
- 📁 Files: Modified `frontend/src/lib/auth.ts`.
- 🔁 Next prompts: none
- 🧠 Reflection: This change ensures consistency between frontend API calls and backend expectations for login, offering a cleaner API interaction.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): n/a
