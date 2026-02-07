# Tasks: Phase 2 Full-Stack Todo Web App

## Phase 1: Setup
- [ ] T-001: Initialize FastAPI in `backend/` with SQLModel.
- [ ] T-002: Initialize Next.js in `frontend/` with Tailwind.
- [ ] T-003: Configure `.env` for Neon DATABASE_URL.

## Phase 2: Foundational (Database & Models)
- [ ] T-004: Create `User` model (UUID, email, name).
- [ ] T-005: Create `Task` model (ID, title, status, user_id).
- [ ] T-006: Run initial migration to create tables in Neon.

## Phase 3: Authentication Bridge
- [ ] T-007: Setup Better Auth in `frontend/src/lib/auth.ts`.
- [ ] T-008: Implement `get_current_user` in `backend/core/security.py` using session lookup.

## Phase 4: CRUD with Isolation
- [ ] T-009: Implement `GET /tasks` (Filter by current user).
- [ ] T-010: Implement `POST /tasks` (Auto-link to current user).
- [ ] T-011: Create Dashboard UI in Next.js.