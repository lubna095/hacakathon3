# BetterAuth Architecture

## Trust Boundaries

- Client: untrusted
- Server: trusted
- Database: authoritative

## Recommended Setup

- Session-based auth
- HTTP-only cookies
- Server-side session validation
- Middleware-based protection

## Common Mistake

❌ Client-only auth guards  
✅ Server + middleware enforcement
