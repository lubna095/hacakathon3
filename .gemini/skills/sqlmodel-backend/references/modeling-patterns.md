# SQLModel Modeling Patterns

## Model Separation

- User (table=True)
- UserCreate
- UserRead
- UserUpdate

Never expose DB models directly to clients.

## Constraints

- nullable=False for required fields
- unique=True where needed
- ForeignKey for relations

## Relationships

- Always define back_populates
- Avoid implicit lazy loading
