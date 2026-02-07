---
ID: 13
TITLE: Fix ASGI App Error
STAGE: general
DATE_ISO: 2026-01-07
SURFACE: agent
MODEL: claude-3-5-sonnet
FEATURE: none
BRANCH: main
USER: user
COMMAND: ""I am getting Error loading ASGI app. Could not import module 'main'.Confirm the exact file path of my FastAPI entry point (is it backend/main.py or backend/app/main.py?).Give me the exact command to run the server from the backend directory.If the file is inside an app folder, should I run uvicorn app.main:app --reload instead?""
LABELS: ["hackathon", "phase-2", "backend", "asgi", "uvicorn", "error"]
LINKS:
  SPEC: null
  TICKET: null
  ADR: null
  PR: null
FILES_YAML:
  - backend/main.py
TESTS_YAML: []
PROMPT_TEXT: |
  "I am getting Error loading ASGI app. Could not import module 'main'.Confirm the exact file path of my FastAPI entry point (is it backend/main.py or backend/app/main.py?).Give me the exact command to run the server from the backend directory.If the file is inside an app folder, should I run uvicorn app.main:app --reload instead?"
RESPONSE_TEXT: |
  You've diagnosed the issue perfectly. The error "Could not import module 'main'" almost always points to running `uvicorn` from the wrong directory.

  Here are the confirmed details:

  **1. File Path Confirmation:**
  Your FastAPI entry point is located at **`backend/main.py`**.

  **2. Exact Command:**
  To run the server, you must first navigate into the `backend` directory. From there, the correct command is:

  ```sh
  uvicorn main:app --reload
  ```

  **3. Explanation:**
  You are correct. The command `uvicorn main:app` tells Uvicorn to look for a file named `main.py` (the `main` part) in the *current directory* and use the FastAPI instance named `app` (the `:app` part) from within that file.

  If the file had been located at `backend/app/main.py`, your suggested command of `uvicorn app.main:app --reload` (run from the `backend` directory) would have been the correct one.
OUTCOME: PHR created.
EVALUATION: Provided the user with the correct command and explanation to fix their ASGI error.
---
