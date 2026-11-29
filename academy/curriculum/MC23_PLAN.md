# MC23 Docker Compose: plan (restructured into 4 lessons, L188-L191)

App: CloudCart v2.0.0 (cloudcart/ in this repo). Optional PostgreSQL storage through JDBC, switched on by DB_URL, DB_USER, DB_PASSWORD. /health reports "database": UP/DOWN/disabled and returns 503 when the database is down. Orders survive restarts when the database volume survives.

| Lesson | Objectives | Topic |
|---|---|---|
| L188 | MC23-O01, O02 | Compose file anatomy: services, image vs build, ports, networks, named volumes; first `docker compose up` with CloudCart and PostgreSQL |
| L189 | MC23-O03, O04 | Start order and readiness: depends_on with service_healthy, health checks, environment configuration, .env files |
| L190 | MC23-O05, O06 | Persist and inspect data (psql in the db service, volume survives down), logs, exec, connectivity troubleshooting (wrong host, wrong password, db down) |
| L191 | MC23-O07 + mastery | `docker compose config`, clean reproducible teardown, mastery lab (lab191, check N of N) |

Next domain: MC24 Container Registries and Software Supply Chain.
