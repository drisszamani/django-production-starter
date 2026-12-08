# ADR 0002 — Runtime and dependency strategy

- Status: Proposed
- Context: A starter needs maintained dependencies and reproducible environments.
- Decision: Python 3.13, Django 5.2 LTS, Django REST Framework and PostgreSQL. Use uv with a committed lockfile, the same lockfile for CI and container builds, and reviewed dependency updates. Pin the interpreter version and use a supported patch release.
- Alternatives: newest Django feature line; unpinned pip installs; SQLite as the production default.
- Consequences: Stable support horizon and closer parity with production, at the cost of periodic dependency maintenance. Verify package compatibility and lock resolution in CI before release.
- References: https://www.djangoproject.com/download/ ; https://www.django-rest-framework.org/
