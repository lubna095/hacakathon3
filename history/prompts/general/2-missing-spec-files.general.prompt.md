---
ID: 2
TITLE: Missing Spec Files
STAGE: general
DATE_ISO: 2026-01-07
SURFACE: agent
MODEL: claude-3-5-sonnet
FEATURE: none
BRANCH: main
USER: user
COMMAND: "STRICT INSTRUCTION: > 1. You MUST follow the existing reference code provided in the files. 2. Do not change the architecture: We are using FastAPI (Backend), Next.js (Frontend), SQLModel (ORM), and Better Auth (Authentication). 3. Refer to specs/phase2-web/plan.md and specs/phase2-web/tasks.md for every step. 4. Ensure User Isolation is maintained: The backend must verify the session token against the database for every request as seen in backend/core/security.py. 5. Use the existing frontend/src/lib/api.ts for all API calls; do not create new fetch logic. 6. If you need to modify a file, explain why it's necessary to maintain compatibility with the reference code."
LABELS: ["hackathon", "phase-2", "specs", "missing-files"]
LINKS:
  SPEC: null
  TICKET: null
  ADR: null
  PR: null
FILES_YAML:
  - history/prompts/general/2-missing-spec-files.general.prompt.md
TESTS_YAML: []
PROMPT_TEXT: |
  STRICT INSTRUCTION: > 1. You MUST follow the existing reference code provided in the files. 2. Do not change the architecture: We are using FastAPI (Backend), Next.js (Frontend), SQLModel (ORM), and Better Auth (Authentication). 3. Refer to specs/phase2-web/plan.md and specs/phase2-web/tasks.md for every step. 4. Ensure User Isolation is maintained: The backend must verify the session token against the database for every request as seen in backend/core/security.py. 5. Use the existing frontend/src/lib/api.ts for all API calls; do not create new fetch logic. 6. If you need to modify a file, explain why it's necessary to maintain compatibility with the reference code."
RESPONSE_TEXT: |
  I've searched the project and cannot find the `specs/phase2-web/plan.md` and `specs/phase2-web/tasks.md` files you mentioned. My instructions are to strictly follow these specifications for every step.

  Could you please provide the content for both `plan.md` and `tasks.md`? Once I have them, I can proceed with the tasks for Phase 2.
OUTCOME: PHR created.
EVALUATION: Blocked on missing spec files.
---
