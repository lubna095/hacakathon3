---
name: better-auth
description: End-to-end authentication and authorization workflows using BetterAuth. Use when Claude needs to design, implement, debug, migrate, or audit authentication systems including login/signup, sessions, cookies, OAuth providers, protected routes, and auth middleware in modern web apps (Next.js, FastAPI, backend APIs).
---

# BetterAuth Skill

This skill provides **procedural guidance** for implementing secure authentication using BetterAuth.  
It assumes the agent already understands general auth concepts and focuses only on **BetterAuth-specific workflows, pitfalls, and correct patterns**.

---

## Core Principles

- Server is the source of truth
- Frontend state is never trusted
- Cookies > localStorage
- Authentication ≠ Authorization
- Secure defaults first, customization second

---

## Supported Scenarios

Use this skill to:

- Set up BetterAuth from scratch
- Integrate BetterAuth with Next.js App Router
- Implement login / signup / logout
- Configure sessions and cookies
- Add OAuth providers (Google, GitHub)
- Protect routes and APIs
- Debug common auth failures
- Migrate from another auth solution

---

## Quick Start Workflow

### 1. Define Auth Strategy

Decide **once**, early:

- Session-based auth (recommended for web)
- Token-based auth (APIs / mobile)

> Default: **Session + HTTP-only cookies**

---

### 2. Initialize BetterAuth

- Configure BetterAuth on the **server**
- Register providers (Credentials, OAuth)
- Define session + cookie options

👉 See: `references/architecture.md`

---

### 3. Implement Core Flows

Minimum required flows:

- Signup
- Login
- Logout
- Session retrieval
- Auth guard (middleware)

👉 See: `references/common-flows.md`

---

### 4. Protect Access

- Backend: middleware / dependency guards
- Frontend: server-side checks (not client-only)

Never rely on UI-only protection.

---

### 5. Validate Security

Before considering auth “done”:

- Cookies are HttpOnly + Secure
- Sessions expire
- Logout invalidates session
- No secrets exposed to client

👉 See: `references/security-checklist.md`

---

## Debugging Playbook

When auth fails, always check **in this order**:

1. Is the request reaching the auth handler?
2. Is the session/cookie present?
3. Is it being validated server-side?
4. Is middleware blocking access?
5. Is environment config correct?

Auth bugs are **boundary bugs**.

---

## Decision Rules

### Proceed Autonomously When

- Adding protected routes
- Fixing cookie flags
- Debugging login issues
- Adding non-breaking providers

### Require Human Approval When

- Changing auth strategy
- Rotating secrets
- Modifying production cookie behavior
- Migrating existing users

---

## References

- Architecture & trust boundaries → `references/architecture.md`
- Login / signup / OAuth flows → `references/common-flows.md`
- Security hardening checklist → `references/security-checklist.md`
