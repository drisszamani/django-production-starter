# ADR 0001 — Start with a modular monolith

- Status: Proposed
- Context: A reusable starter should remain easy to understand, deploy and extend.
- Decision: Use one Django application deployment with explicit domain modules and PostgreSQL. Use Django's ORM and transaction management directly. Split services only when ownership, scaling or isolation requirements justify it.
- Alternatives: A distributed microservice template; a single unstructured Django app.
- Consequences: Simpler operations and transactions, but boundaries require deliberate enforcement. A shared process and database do not provide service-level failure isolation.
- Revisit when: measured scaling, deployment independence or security isolation requires a different topology.
