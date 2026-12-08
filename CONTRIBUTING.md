# Contributing

Use small, focused changes and describe the problem before the implementation. Discuss architectural changes in an issue or ADR.

- Branch names: `feat/short-description`, `fix/short-description`, `docs/short-description`.
- Commit messages: Conventional Commits (for example, `feat: add readiness endpoint`).
- Pull requests: include rationale, scope, tests, risks and rollback considerations; do not merge failing checks.
- Tests: cover failure behavior and permissions as well as success paths. Use PostgreSQL for database integration tests.
- Never commit credentials, customer data or proprietary code. Use fictional data in examples.

The executable development workflow will be documented with phase 1. Until then, contributions are limited to architecture and documentation.
