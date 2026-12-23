# Expense Tracker API Design

## Endpoints

| Method | Path | Request body | Success | Errors |
| :--- | :--- | :--- | :--- | :--- |
| `GET` | `/expenses` | none (query: `category`, `limit`, `offset`) | `200` + list | `400` |
| `POST` | `/expenses` | `{amount, currency, category, note}` | `201` + created object + `Location` header | `422` |
| `GET` | `/expenses/{id}` | none | `200` | `404` |
| `PUT` | `/expenses/{id}` | full object (`{amount, currency, category, note}`) | `200` | `404`, `422` |
| `PATCH` | `/expenses/{id}` | partial object (any subset of fields; `amount`, `currency`, `category` cannot be `null`) | `200` | `404`, `422` |
| `DELETE` | `/expenses/{id}` | none | `204` | `404` |
| `GET` | `/summary/monthly` *(planned)* | query: `month`, `currency` | `200` | `400` |

## Design Rationale

Using plural nouns (`/expenses`) establishes a consistent resource hierarchy where the base path represents a collection and `/{id}` cleanly addresses a single item within it. Returning `201 Created` with a `Location` header confirms that a new resource was persisted and directs the client to its canonical URI, whereas `204 No Content` signals a successful deletion without transmitting a redundant response payload. To prevent duplicate submissions on retries *(planned)*, the `POST` endpoint would accept an `Idempotency-Key` header and return `409 Conflict` if a matching key or identical transaction fingerprint has already been processed. Authentication *(planned)* would sit in the `Authorization: Bearer <token>` HTTP header, evaluated by middleware before route handlers execute so unauthenticated requests fail fast with `401 Unauthorized`. Finally, separating `400` (malformed query syntax) from `422` (valid JSON that fails schema or business validation) gives API consumers clear, actionable feedback during debugging.
