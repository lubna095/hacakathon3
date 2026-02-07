---
id: 28
title: Debug frontend login flow
stage: refactor
date: 2026-01-19
surface: agent
model: gemini
feature: phase3-frontend
branch: main
user: user
command: None
labels: [bugfix, frontend, login]
links:
  spec: specs/phase3-frontend/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - frontend/src/lib/auth.ts
tests:
 (none)
---

## Prompt

"Gemini, the Login button is doing nothing and showing no errors. Please debug the flow:Frontend: In src/lib/auth.ts, add console.log before and after the api.post call. Also, add a try-catch block to alert any hidden errors.Form Handling: Check the login form component. Ensure e.preventDefault() is called so the page doesn't just refresh silently.Backend Logs: Check if the backend terminal shows any activity when the button is clicked. If not, the baseURL in frontend api.ts might be wrong (e.g., pointing to port 3000 instead of 8000)."

## Response snapshot

I have debugged the frontend login flow as you requested. Here are the steps I took and my findings:

1.  **Instrumented `src/lib/auth.ts`**: I've added `console.log` statements to the `login` function to show when a login attempt starts and what the response is. I also wrapped the API call in a `try-catch` block that will now `alert()` you of any errors, which should help make silent failures visible.

2.  **Checked Form Handling**: I inspected `src/app/login/page.tsx` and confirmed that the form's `onSubmit` handler correctly calls `e.preventDefault()`, so the page should not be refreshing on submission.

3.  **Verified API Base URL**: I checked `src/lib/api.ts` and confirmed that the `baseURL` is correctly set to `"http://127.0.0.1:8000/api/v1"`, which points to your backend.

With these changes, you should now see detailed logs in your browser's developer console and an alert if the login API call fails. Please try logging in again and check the console and for any alert popups. This should give us a clear indication of where the process is failing.

## Outcome

- ✅ Impact: Instrumented the frontend login flow to provide better error reporting and logging, helping to diagnose why the login button appears to do nothing.
- 🧪 Tests: (none)
- 📁 Files: 
    - `frontend/src/lib/auth.ts`: Modified to add logging and error alerting.
- 🔁 Next prompts: User can now test the login flow and report back with more detailed error information from the browser console.
- 🧠 Reflection: The user's debugging instructions were very clear and helpful. By following them, I've put in place the necessary instrumentation to get to the root cause of the problem.

## Evaluation notes (flywheel)

- Failure modes observed: (none)
- Graders run and results (PASS/FAIL): (none)
- Prompt variant (if applicable): null
- Next experiment: (none)
