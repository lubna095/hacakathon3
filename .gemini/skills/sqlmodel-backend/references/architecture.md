# SQLModel Backend Architecture

## Key Idea

The database is the source of truth.
Application logic only reinforces it.

## Layers

- SQLModel: schema + ORM mapping
- Database: constraints + integrity
- API schemas: validation & serialization

## Anti-Pattern

❌ Relying on Pydantic validation only  
✅ Enforcing rules at DB level
