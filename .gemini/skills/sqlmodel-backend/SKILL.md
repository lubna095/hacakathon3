---
name: sqlmodel-backend
description: Backend database modeling and persistence workflows using SQLModel. Use when Claude needs to design, implement, review, migrate, or debug SQLModel-based schemas, relationships, queries, and Alembic migrations in FastAPI or Python backend applications.
---

# SQLModel Backend Skill

This skill provides **procedural guidance** for using SQLModel correctly in backend systems.
It focuses on **schema correctness, data integrity, and safe migrations**, not generic ORM theory.

Databases are long-lived contracts.  
Mistakes here are expensive.

---

## Core Principles

- Database enforces truth, not application code
- Explicit constraints > implicit assumptions
- Migrations are code, not side effects
- Models ≠ API schemas
- Correctness before performance

---

## Supported Scenarios

Use this skill to:

- Design SQLModel schemas
- Create and review relationships
- Separate DB models from API schemas
- Configure Alembic migrations
- Safely evolve schemas
- Debug data inconsistency issues
- Optimize queries and indexes

---

## Quick Start Workflow

### 1. Identify the Domain Entity

Before writing a model, decide:

- What real-world concept does this table represent?
- What must always be true?
- What fields are optional vs required?

If unclear → stop and redesign.

---

### 2. Define SQLModel Classes

- Use SQLModel for DB tables
- Separate Create / Read / Update schemas
- Avoid reusing DB models as request bodies

👉 See: `references/modeling-patterns.md`

---

### 3. Configure Relationships

- Always define foreign keys
- Use explicit `back_populates`
- Decide cascade behavior intentionally

Implicit relationships cause bugs.

---

### 4. Initialize Migrations

- Set up Alembic early
- Autogenerate ≠ trust blindly
- Review every migration manually

👉 See: `references/migrations.md`

---

### 5. Query Safely

- Prefer explicit joins
- Avoid ORM magic in hot paths
- Add indexes for query patterns

👉 See: `references/query-guidelines.md`

---

## Debugging Playbook

When database behavior is wrong:

1. Inspect actual table schema
2. Verify constraints exist in DB
3. Check nullable vs required fields
4. Review migration history
5. Examine generated SQL if needed

If it’s not enforced in the DB, it’s not enforced.

---

## Decision Rules

### Proceed Autonomously When

- Adding new tables
- Adding nullable columns
- Adding indexes
- Non-breaking migrations
- Schema review and analysis

### Require Human Approval When

- Dropping columns or tables
- Changing primary keys
- Making nullable → non-nullable without backfill
- Production migrations on large datasets

---

## References

- Architecture & data contracts → `references/architecture.md`
- Modeling & relationships → `references/modeling-patterns.md`
- Alembic migrations → `references/migrations.md`
- Query & performance rules → `references/query-guidelines.md`
