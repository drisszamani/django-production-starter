# Django Production Starter

A production-oriented foundation for maintainable Django REST APIs.

**Status: inception (pre-alpha).** Architecture and contribution conventions are established; the executable application, dependencies and deployment pipeline are not yet implemented or validated.

## Goals

- Secure defaults, explicit configuration and a modular domain structure.
- Reproducible dependencies, automated tests and CI quality gates.
- Operational visibility and clear deployment responsibilities.
- Small, composable primitives instead of a feature-heavy SaaS boilerplate.

## Non-goals

- A turnkey multi-tenant platform, a generic enterprise framework, or a guarantee of production security.
- Microservices, distributed queues or mandatory infrastructure before a use case requires them.

## Documentation

- [Architecture and boundaries](docs/architecture.md)
- [ADR 0001 — modular monolith](docs/adr/0001-modular-monolith.md)
- [ADR 0002 — runtime and dependency strategy](docs/adr/0002-runtime-and-dependencies.md)
- [Delivery roadmap](docs/roadmap.md)
- [Contributing](CONTRIBUTING.md)
- [Security policy](SECURITY.md)

## License

MIT is proposed; a license will be published once the repository owner approves it.
