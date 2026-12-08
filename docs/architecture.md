# Architecture

Status: proposed initial architecture. No runtime claims are made.

## Context

The starter is intended for small engineering teams building HTTP APIs and operational applications. It supplies foundations, not business-specific workflows.

```mermaid
flowchart LR
    Client[API consumer] --> API[Django REST API]
    subgraph Application[Modular Django application]
        API --> Domain[Domain modules]
        Domain --> ORM[Django ORM]
    end
    ORM --> DB[(PostgreSQL)]
```

## Proposed layout

```text
config/              # settings, URL configuration, ASGI and WSGI
apps/                # independently owned Django domain applications
  accounts/          # identity; custom user before the first migration
  health/            # liveness and readiness endpoints
tests/               # cross-module integration and contract tests
docs/                # architectural decisions and operational guidance
```

Domain modules own their models and business rules. Keep simple CRUD simple; introduce a service layer for non-trivial workflows and transactional boundaries. Avoid a generic repository abstraction over the Django ORM. Cross-module operations must use explicit interfaces, not implicit signals by default.

## Security boundaries

Authentication identifies the caller; authorization is checked at every protected operation. Session authentication must retain CSRF protection. Credentials and tokens must never appear in logs or source control. Public endpoints require explicit permissions; default API permissions should deny unauthenticated access. Do not implement custom cryptography or a custom token format.

## Operational model

Liveness checks process availability without dependency checks. Readiness checks critical dependencies with bounded failure behavior. Structured logs exclude secrets and personal data. Production HTTPS and proxy trust configuration must match the deployment topology. No claim of production readiness is valid until deployment-specific verification is performed.

Redis, background workers, audit events and tenant isolation are separate decisions driven by use cases. They are not mandatory infrastructure for the initial release.
