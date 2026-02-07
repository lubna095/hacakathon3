# Implementation Plan: Phase 2 Full-Stack Todo Web App

**Status**: Planning | **Stack**: FastAPI, Next.js, SQLModel, Better Auth, Neon DB

## Summary
Transitioning the Todo app from a console prototype to a full-stack web application. We will use a monorepo structure with a focus on User Isolation and Database Persistence.

## Project Structure
- `backend/`: FastAPI + SQLModel (Port 8000)
- `frontend/`: Next.js + Better Auth (Port 3000)

## Technical Architecture
1. **Auth**: Better Auth (Frontend) will manage sessions.
2. **Security**: Backend will verify the session directly from the database `session` table.
3. **Database**: SQLModel with `User` and `Task` tables.
4. **CORS**: Backend must allow `http://localhost:3000`.

## Implementation Phases
1. **Setup**: Project initialization and DB connection.
2. **Foundational**: Defining Models (User, Task).
3. **Auth**: Integrating Better Auth bridge.
4. **CRUD**: User-isolated Todo endpoints.