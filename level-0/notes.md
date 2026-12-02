# Level 0 — Python & Software Engineering Fundamentals

## Key Takeaways from Building `fxwatch`

- **Environment & Packaging (`uv` + `src/` layout):** Managed dependencies and virtual environments with `uv` (`pyproject.toml` + `uv.lock`), keeping package code cleanly isolated under `src/fxwatch/` and defining a CLI entry point via `[project.scripts]`.
- **Async HTTP & Lifecycle Management (`httpx`):** Built an async context manager (`__aenter__` / `__aexit__`) around `httpx.AsyncClient` so connection pools are reused across requests and closed automatically on exit.
- **Controlled Concurrency (`asyncio.gather` + `Semaphore`):** Used `asyncio.Semaphore` to cap in-flight requests and prevent rate-limiting, paired with `asyncio.gather(..., return_exceptions=True)` so a single invalid currency fails gracefully without crashing the batch.
- **Runtime Validation & Error Boundaries (`Pydantic`):** Validated external API payloads at the boundary with Pydantic models (`Field(gt=0)` constraints) and mapped raw `httpx` HTTP/timeout errors into domain-specific exceptions (`InvalidCurrencyError`, `FxApiError`).
- **Testable I/O & Mocked Async Tests (`pathlib` + `pytest` + `respx`):** Separated serialization (`pathlib`, `csv.DictWriter`, streaming generators with `yield`) from network logic, and verified ordering, partial failures, and concurrency limits offline using `respx` and `pytest-asyncio`.
