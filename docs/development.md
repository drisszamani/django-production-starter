# Development setup (draft)

Prerequisites: uv, Docker with Compose and a supported Python 3.13 patch version.

```sh
docker compose up -d --wait postgres
uv python install 3.13
uv lock
uv sync --locked
uv run python manage.py makemigrations accounts
uv run python manage.py migrate
uv run python manage.py runserver
```

The first maintainer must generate and commit both the lockfile and the initial
accounts migration. The draft does not satisfy the merge criteria until both
are committed and CI passes. Subsequent clones should use `uv sync --locked`
and `migrate` without regenerating migrations or the lockfile.

To test using the local PostgreSQL instance:

```sh
export POSTGRES_DB=starter POSTGRES_USER=starter POSTGRES_PASSWORD=starter-local
uv run pytest
DJANGO_SETTINGS_MODULE=config.settings.test uv run mypy config apps tests manage.py
uv run ruff check .
uv run ruff format --check .
```

Local defaults are deliberately non-secret and only suitable for loopback
development. The production settings are preliminary; no reference deployment
has been validated. TLS termination, trusted proxies, HSTS, database query and
probe timeouts, secret rotation, backup/restore, and runtime serving must be
designed and verified before deployment. The readiness endpoint catches database
errors but does not independently enforce an end-to-end request deadline.
The identity endpoint uses Django session authentication; login endpoints,
token issuance and role management are out of scope for this increment.
