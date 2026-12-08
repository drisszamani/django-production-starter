# Delivery roadmap

## 0 — Inception
- Establish scope, architecture decisions, contribution and security policies.
- Repository owner approves license and public release.

## 1 — Executable baseline
- Initialize uv, resolve and commit the lockfile; define Python and supported Django versions.
- Establish settings, custom user model before initial migrations, health endpoints and PostgreSQL development environment.
- Add test coverage for settings, health behavior, database migrations and authentication defaults.
- CI: formatting, lint, type checking, migration checks, tests, dependency audit.
- Acceptance: a clean clone can reproduce the environment and all quality gates pass.

## 2 — Identity and authorization
- Choose authentication based on client architecture; define Django Groups and permissions baseline.
- Test authenticated and unauthorized requests, object-level access and privilege boundaries.
- Add OpenAPI schema and validate contracts.

## 3 — Operational hardening
- Build a non-root production image, documented migration and static asset strategy, deployment checks, logging and request correlation.
- Define backup/restore and incident guidance; verify deployment on a reference environment.
- Introduce Redis and Celery only with a justified workflow and tests for retries and idempotency.

## 4 — Reference release
- Add a minimal example domain; validate documentation on a clean environment.
- Review security, dependency provenance, license and reproducibility. Publish a pre-release with known limitations before a stable tag.

Every phase requires reviewed changes and reproducible evidence. Coverage is a diagnostic, not a substitute for testing critical behavior.
