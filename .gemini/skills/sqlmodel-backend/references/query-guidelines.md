# SQLModel Query Guidelines

## Prefer

- Explicit select()
- Explicit joins
- Clear filters

## Avoid

- Hidden lazy loads
- N+1 queries
- ORM magic in performance paths

## Indexing

Add indexes for:
- Foreign keys
- Frequently filtered columns
