# FinSight — Daily Sprint Checklist (26 Dec 2026 to 10 Jan 2027)

**Target:** a working, tested, deployed FinSight portfolio analytics application by 10 January 2027.

**Planning basis:** the latest uploaded repository ZIP plus *FinSight Sprint Plan: Dec 26 to Jan 10*. This version preserves the sprint's core targets (migrations/CI, authentication, transactions, FIFO, import and price ingestion, XIRR, deployment, auth hardening, Kubernetes) and adds the missing frontend-to-backend integration work identified in the repository.

---

## 0. Confirmed starting point from the uploaded repository

### Present in the ZIP

- [x] FastAPI application in `backend/main.py`.
- [x] Root and health endpoints.
- [x] Portfolio `POST`, `GET`, `GET by ID`, `PUT`, and `DELETE` endpoints.
- [x] Pydantic create/update/response models and request validation.
- [x] SQLAlchemy `Portfolio` model and PostgreSQL engine/session setup.
- [x] Database initialization script using `Base.metadata.create_all()`.
- [x] Static pages: `frontend/index.html`, `frontend/portfolio.html`, `frontend/analytics.html`.
- [x] Shared stylesheet: `frontend/css/style.css`.
- [x] `.gitignore`, `requirements.txt`, `README.md`, and `LICENSE`.

### Not present in the ZIP / still pending

- [ ] Automated tests: `tests/` contains only `.gitkeep`.
- [ ] `PATCH` endpoint. The current `PUT` uses `exclude_unset=True`, so its behaviour is partial-update-like; settle the semantics and test them. Keep `PUT` as replacement and add `PATCH` for partial changes, or explicitly document and consistently choose another contract.
- [ ] Reject whitespace-only portfolio names (a one-character space currently satisfies `min_length=1`).
- [ ] Alembic migrations; the current database setup relies on `create_all()`.
- [ ] Backend routers/schemas/services split; the API and Pydantic classes currently live in `main.py`.
- [ ] GitHub Actions CI workflow.
- [ ] User model, password hashing, JWT authentication, and portfolio ownership.
- [ ] Instruments and transactions data model/API.
- [ ] FIFO holdings and realised P&L.
- [ ] Oversell protection, concurrency protection, and idempotent CSV import.
- [ ] Market-price ingestion and price history.
- [ ] Unrealised P&L, allocation, and XIRR.
- [ ] JavaScript files, frontend event handling, CORS configuration, and live frontend/API calls.
- [ ] Automated browser/end-to-end checks.
- [ ] Docker, deployment, refresh-token rotation, rate limiting, and Kubernetes manifests.
- [ ] README reflects the current frontend and actual project structure; it still says the frontend is coming soon.

**Important:** the ZIP proves that the code/configuration is present or absent; it does not by itself prove that a live PostgreSQL instance, remote CI run, or deployed service is currently working. Re-run those gates on the development machine.

---

## 1. Daily operating rules

- A day is complete only when its **gate** passes. If it does not, use the first available work block the next day to close it before starting stretch work.
- Write tests on the same day as the feature. Do not postpone tests to the end.
- Understand the concept, close the reference material, then implement the core logic yourself. Pay particular attention to authentication, FIFO, and XIRR.
- Aim for at least **three meaningful commits per day** when the day's work supports it. Keep commits coherent; do not create meaningless commits just to hit a number.
- Stretch work is allowed only after the day's gate passes.
- If two days behind, drop **CSV import first**, then **XIRR**. Keep authentication, FIFO, tests, and deployment. (The project should still expose clearly labelled limitations if a deprioritised feature is omitted.)
- Before changing code, inspect the current branch and run `git status`. After work, run tests, `git diff --check`, inspect `git status`, then commit and push.

## 2. Time budget

The sprint PDF proposes five project hours per day. The established study schedule is tighter until 2 January, so this checklist uses the available project allocation rather than pretending those hours are available:

### 26 December–2 January: 3.5 project hours/day

- [ ] Learning: 20 minutes.
- [ ] Main implementation: 1 hour 50 minutes.
- [ ] Finish, test, debug, and commit: 50 minutes.
- [ ] Explain aloud and complete the daily note: 30 minutes.

### 3–10 January: at least 8 project hours/day

- [ ] Learning/design: 30 minutes.
- [ ] Main implementation: 5 hours.
- [ ] Testing, integration, debugging, and Git: 1 hour 30 minutes.
- [ ] Explain aloud and complete the daily note: 1 hour.

The 20–30 minute learning block is included in the day's project allocation. Keep the existing Computer Architecture and other-learning commitments through 2 January; the project sprint expands from 3 January.

---

# Phase 1 — Foundation and core logic

## Saturday, 26 December 2026 — Close out CRUD quality and establish tests

**Focus:** harden the existing PostgreSQL-backed portfolio CRUD instead of rebuilding it.

### Learning
- [ ] Learn the contract difference between `PUT` (replacement) and `PATCH` (partial modification).
- [ ] Review Pydantic field validation, SQLAlchemy transaction boundaries, and FastAPI `TestClient`.

### Implementations / coding / tests / commits
- [ ] Run the current app against the local PostgreSQL database and verify all five existing portfolio endpoints.
- [ ] Decide and implement consistent `PUT`/`PATCH` semantics. Prefer true replacement for `PUT` and a separate `PATCH` endpoint for partial updates.
- [ ] Reject blank and whitespace-only portfolio names; preserve the intended behaviour for an omitted description versus an explicit `null` description.
- [ ] Use named FastAPI status constants consistently, including 422 responses.
- [ ] Make SQLAlchemy SQL echo configurable and default it off outside local debugging.
- [ ] Add pytest coverage for create, list, get-by-ID, update, delete, validation failures, missing IDs, and empty updates.
- [ ] Use an isolated test database/session override; tests must not damage development data.
- [ ] Run the full test suite and `git diff --check`.
- [ ] Make meaningful commits for API semantics/validation, tests, and configuration/docs; push the branch.

**Gate:** CRUD tests pass against a clean test database; validation and missing-resource cases return the intended status codes; development startup still works.

**Explain aloud:** What is the difference between PUT and PATCH, and why should an API make that contract explicit?

**Stretch, only after the gate:** add pagination to `GET /portfolios`.

### Daily Notes — complete all five
- [ ] 1. What I built.
- [ ] 2. Why I did it this way, and one alternative I rejected.
- [ ] 3. What broke and how I found the cause.
- [ ] 4. What could still fail.
- [ ] 5. Today's interview question, answered in my own words: PUT vs PATCH.

---

## Sunday, 27 December 2026 — Backend structure, migrations, and CI

**Focus:** turn the single-file API into a maintainable backend and make database changes reproducible.

### Learning
- [ ] Learn the responsibilities of routers, schemas, services, and database/model modules.
- [ ] Learn what Alembic revisions do and how GitHub Actions runs tests on pushes/pull requests.

### Implementations / coding / tests / commits
- [ ] Create a clear backend structure for routers, schemas, services, models, and database configuration.
- [ ] Move portfolio endpoints out of `main.py` into a portfolio router without changing their public behaviour.
- [ ] Move Pydantic request/response models into schemas.
- [ ] Put reusable business rules in a service layer; keep route handlers thin.
- [ ] Add Alembic and configure it to read the project's database URL and SQLAlchemy metadata.
- [ ] Create and inspect the initial migration for the existing portfolio table.
- [ ] Verify a fresh empty database can be created entirely by applying migrations; stop relying on `create_all()` as the production schema-management path.
- [ ] Add a GitHub Actions workflow that installs dependencies and runs pytest.
- [ ] Test both a clean migration and an upgrade from the current schema.
- [ ] Commit the refactor, migration setup, tests, and CI separately; push and confirm CI is green.

**Gate:** a fresh database builds from Alembic migrations and the GitHub Actions test workflow passes.

**Explain aloud:** Why introduce a service layer instead of placing all business logic in FastAPI route functions?

**Stretch:** add Ruff to CI and fix the reported issues.

### Daily Notes — complete all five
- [ ] 1. What I built.
- [ ] 2. Why I did it this way, and one alternative I rejected.
- [ ] 3. What broke and how I found the cause.
- [ ] 4. What could still fail.
- [ ] 5. Today's interview question, answered in my own words: What problem does a service layer solve?

---

## Monday, 28 December 2026 — Signup, login, and portfolio ownership

**Focus:** introduce users and ensure portfolios belong to their owners.

### Learning
- [ ] Learn password hashing versus encryption; understand why passwords must be hashed, not reversibly encrypted.
- [ ] Learn the structure of a signed JWT: header, payload, signature, expiry, and why a signed JWT is not encrypted by default.
- [ ] Review Argon2 password hashing and PyJWT token creation/verification.

### Implementations / coding / tests / commits
- [ ] Add a `User` SQLAlchemy model and an Alembic migration.
- [ ] Add signup and login request/response schemas with validation.
- [ ] Hash passwords with Argon2 using `pwdlib`; never store or log plaintext passwords.
- [ ] Implement signup and login endpoints; return a short-lived access JWT on successful login.
- [ ] Add an authenticated-user dependency that verifies the token and resolves the current user.
- [ ] Add `user_id` ownership to portfolios and migrate existing data safely (define a development-data migration/cleanup strategy).
- [ ] Scope list/get/update/delete portfolio operations to the authenticated owner.
- [ ] Return 404 when a user attempts to access another user's portfolio, avoiding disclosure of another user's resource.
- [ ] Add tests for duplicate signup, bad password, invalid/expired token, unauthenticated access, and cross-user portfolio access.
- [ ] Commit model/migration, auth implementation, ownership enforcement, and tests; push and verify CI.

**Gate:** User A cannot retrieve, update, or delete User B's portfolio; authentication and ownership tests pass.

**Explain aloud:** What is inside a JWT, and why do we hash passwords rather than encrypt them?

**Stretch:** standardise the API error response format.

### Daily Notes — complete all five
- [ ] 1. What I built.
- [ ] 2. Why I did it this way, and one alternative I rejected.
- [ ] 3. What broke and how I found the cause.
- [ ] 4. What could still fail.
- [ ] 5. Today's interview question, answered in my own words: What does a JWT contain, and why hash passwords?

---

## Tuesday, 29 December 2026 — Connect the existing frontend to the API

**Focus:** make the existing HTML/CSS pages interactive. This is an additional milestone because the uploaded repository has static pages but no JavaScript or API calls.

### Learning
- [ ] Learn DOM selection, event listeners, form submission, `fetch()`, Promises, and `async`/`await`.
- [ ] Learn browser same-origin rules and how CORS works.
- [ ] Understand how the frontend should attach an access token to protected API requests.

### Implementations / coding / tests / commits
- [ ] Add a `frontend/js/` directory and separate API communication from page-specific UI logic.
- [ ] Configure FastAPI CORS for the actual local frontend origin(s); do not use unrestricted origins with credentials.
- [ ] Add login/signup UI or a focused authentication page that calls the existing auth endpoints.
- [ ] Implement a reusable API request helper that handles the base URL, JSON, auth headers, non-2xx responses, and network failures.
- [ ] Connect `portfolio.html` to `GET /portfolios` and render the returned database records dynamically.
- [ ] Connect the portfolio form to `POST /portfolios`; validate inputs and refresh the displayed list after success.
- [ ] Add update and delete interactions using the API's actual contract.
- [ ] Show loading, empty, success, and error states; do not silently swallow failed requests.
- [ ] Verify browser interactions against PostgreSQL-backed API data, including a page reload.
- [ ] Add/extend API tests where needed and perform manual browser checks; record any browser-only limitations.
- [ ] Commit API/CORS setup, authentication UI, and portfolio interactions separately; push and verify CI.

**Gate:** a user can sign in and create, view, update, and delete only their own portfolios from the browser; changes persist after reload.

**Explain aloud:** What is CORS, and what happens from the moment a user submits a form until the API response is rendered?

**Stretch:** add client-side filtering/search to the portfolio table.

### Daily Notes — complete all five
- [ ] 1. What I built.
- [ ] 2. Why I did it this way, and one alternative I rejected.
- [ ] 3. What broke and how I found the cause.
- [ ] 4. What could still fail.
- [ ] 5. Today's interview question, answered in my own words: Explain CORS and the browser-to-API request lifecycle.

---

## Wednesday, 30 December 2026 — Instruments and transactions

**Focus:** introduce the actual investment activity model. Portfolio CRUD alone is not enough to calculate holdings or performance.

### Learning
- [ ] Learn why financial quantities and prices should use `Decimal` / SQL `NUMERIC`, not binary floating-point `float`.
- [ ] Learn relational constraints, foreign keys, unique constraints, and indexes; know which queries each index supports.

### Implementations / coding / tests / commits
- [ ] Add an `Instrument` model with symbol, exchange, and display/name fields; define a uniqueness rule for the exchange-symbol combination.
- [ ] Add a `Transaction` model linked to a portfolio and instrument.
- [ ] Represent transaction side/type (buy or sell), quantity, unit price, trade date, and applicable fees/charges using explicit types and constraints.
- [ ] Use `Numeric` database columns and Python `Decimal` values for quantities/prices/money; do not convert financial values through float.
- [ ] Add indexes for the actual lookup/filter paths, such as portfolio, instrument, and trade date.
- [ ] Create Alembic migrations for the new tables and constraints.
- [ ] Add validated request/response schemas and transaction APIs scoped to the authenticated portfolio owner.
- [ ] Test buy and sell creation, invalid quantities/prices, foreign-key failures, duplicate instruments, and ownership.
- [ ] Verify stored/retrieved financial values remain exact Decimal values.
- [ ] Commit models/migrations, API routes/schemas, and tests separately; push and confirm CI.

**Gate:** buy and sell transactions persist with Decimal values; constraints, indexes, ownership, and tests behave as intended.

**Explain aloud:** Why not use floats for money, and how do you decide which columns to index?

**Stretch:** add date-range filtering to transaction retrieval.

### Daily Notes — complete all five
- [ ] 1. What I built.
- [ ] 2. Why I did it this way, and one alternative I rejected.
- [ ] 3. What broke and how I found the cause.
- [ ] 4. What could still fail.
- [ ] 5. Today's interview question, answered in my own words: Why Decimal instead of float, and why index these columns?

---

## Thursday, 31 December 2026 — FIFO holdings and realised P&L

**Focus:** calculate holdings from the transaction ledger instead of storing a second, potentially inconsistent source of truth.

### Learning
- [ ] Learn FIFO lot accounting with buys, partial sells, and multiple acquisition lots.
- [ ] Understand the distinction between realised and unrealised profit/loss.

### Implementations / coding / tests / commits
- [ ] Design a pure FIFO function that accepts a sequence of transactions and returns remaining lots/holdings plus realised P&L.
- [ ] Keep the core FIFO calculation independent of FastAPI, SQLAlchemy, and database sessions.
- [ ] Define deterministic ordering for same-day transactions (trade timestamp or a stable sequence/ID rule).
- [ ] Handle partial sells by consuming the oldest remaining buy lots first.
- [ ] Handle multiple buys, multiple sells, exact lot exhaustion, full position closure, and invalid sequences.
- [ ] Create at least eight hand-calculated test cases, including partial sells; compare expected quantity, cost basis, and realised P&L.
- [ ] Add a service that loads a portfolio's transactions and calls the pure FIFO calculation.
- [ ] Expose a holdings/realised-P&L endpoint scoped to the portfolio owner.
- [ ] Run all unit/API tests and confirm the calculation is deterministic.
- [ ] Commit the pure calculation, service/API integration, and test cases separately; push and verify CI.

**Gate:** all eight hand-worked FIFO cases pass, including partial sells, and realised P&L reconciles to the hand calculations.

**Explain aloud:** Why derive holdings from the transaction ledger instead of storing holdings as another editable table?

**Stretch:** implement average-cost calculation separately for comparison; do not replace FIFO.

### Daily Notes — complete all five
- [ ] 1. What I built.
- [ ] 2. Why I did it this way, and one alternative I rejected.
- [ ] 3. What broke and how I found the cause.
- [ ] 4. What could still fail.
- [ ] 5. Today's interview question, answered in my own words: Why derive holdings instead of storing them?

---

## Friday, 1 January 2027 — Prevent overselling and import broker CSV

**Focus:** protect transaction correctness under concurrent requests and make one broker import repeatable.

### Learning
- [ ] Learn race conditions, database transactions, row-level locks, and isolation at a practical level.
- [ ] Learn idempotency and how to design a stable identity for an imported transaction.

### Implementations / coding / tests / commits
- [ ] Enforce that a sell cannot exceed the available FIFO holding.
- [ ] Perform the check and write in one safe database transaction; use PostgreSQL row locking or another justified concurrency-control design.
- [ ] Add a concurrency test where two sells compete for the same available shares; the combined sells must not oversell.
- [ ] Define a single supported broker CSV format and document its required columns/date/number conventions.
- [ ] Parse and validate CSV rows before writing transactions; report malformed rows clearly.
- [ ] Make imports idempotent using a stable external ID or a carefully defined transaction fingerprint/unique constraint.
- [ ] Re-uploading the same file must not create duplicate transactions.
- [ ] Test duplicate uploads, partially invalid files, sell overshoot, and concurrent sells.
- [ ] Commit the oversell protection, CSV parser/import endpoint, and tests separately; push and verify CI.

**Gate:** two parallel sells cannot oversell the position, and re-uploading the same broker CSV adds no duplicate transactions.

**Explain aloud:** What is a race condition, and what makes an import idempotent?

**Stretch:** return a per-row import error report. If behind schedule, this is the first feature to drop, per the sprint priority rule.

### Daily Notes — complete all five
- [ ] 1. What I built.
- [ ] 2. Why I did it this way, and one alternative I rejected.
- [ ] 3. What broke and how I found the cause.
- [ ] 4. What could still fail.
- [ ] 5. Today's interview question, answered in my own words: What is a race condition, and what makes an import idempotent?

---

## Saturday, 2 January 2027 — NSE prices, portfolio metrics, and XIRR

**Focus:** ingest market prices and turn transaction/holding data into portfolio performance metrics.

### Learning
- [ ] Learn the relevant NSE bhavcopy file structure and how to validate a market-price data file.
- [ ] Learn unrealised P&L, allocation, dated cash flows, and why XIRR differs from simple return.
- [ ] Review a robust root-finding approach for XIRR and its failure conditions (no valid root, poor initial guess, invalid cash flows).

### Implementations / coding / tests / commits
- [ ] Obtain and keep a small representative NSE bhavcopy sample as a test fixture; document its source/date and parsing assumptions.
- [ ] Implement a script/parser that maps bhavcopy symbols to instruments and loads daily prices.
- [ ] Store the price date and source; upsert by instrument/date so reruns do not create duplicates.
- [ ] Handle missing, late, malformed, or stale price files without silently marking old prices as current.
- [ ] Calculate current holding value and unrealised P&L using FIFO remaining lots and the latest available valid price.
- [ ] Calculate portfolio allocation by instrument (and by any supported grouping) using current market value.
- [ ] Implement XIRR from dated portfolio cash flows; define how contributions, withdrawals, buys, sells, fees, and current value enter the cash-flow series.
- [ ] Test XIRR against a spreadsheet for three representative cases; include edge cases and clear errors for cases without a valid solution.
- [ ] Add analytics endpoints and connect the dashboard/analytics page to real values; replace static placeholders where the available data supports it.
- [ ] Add tests for price ingestion idempotency, stale/missing prices, unrealised P&L, allocation, and XIRR.
- [ ] Commit price ingestion, analytics calculations/endpoints, and tests/UI wiring separately; push and verify CI.

**Gate:** holdings show a current value and the price date; rerunning price ingestion creates no duplicates; XIRR agrees with a spreadsheet on three cases.

**Explain aloud:** Why use XIRR instead of simple returns, and what should the system do if the price file is late or broken?

**Stretch:** schedule the price-ingestion script. If two days behind, XIRR is the second feature to drop after CSV import; document the omission rather than presenting a fake metric.

### Daily Notes — complete all five
- [ ] 1. What I built.
- [ ] 2. Why I did it this way, and one alternative I rejected.
- [ ] 3. What broke and how I found the cause.
- [ ] 4. What could still fail.
- [ ] 5. Today's interview question, answered in my own words: Why XIRR instead of simple returns, and how should late/broken price data be handled?

---

# Phase 2 — Ship it

## Sunday, 3 January 2027 — Docker and deployment target selection

**Focus:** make the app reproducible from a clean clone and prepare the deployment path.

### Learning
- [ ] Learn the difference between an image, a container, a volume, and a network.
- [ ] Understand Docker layer caching and why Dockerfile instruction order matters.
- [ ] Review non-root container execution and secret/configuration separation.

### Implementations / coding / tests / commits
- [ ] Write a backend Dockerfile with pinned/runtime dependencies and a non-root application user.
- [ ] Add Docker Compose services for the API and PostgreSQL.
- [ ] Add persistent storage for PostgreSQL and a health check; make API startup wait for database readiness safely.
- [ ] Configure the app entirely through environment variables; keep secrets out of the image and Git.
- [ ] Ensure migrations run in a controlled step and the container does not rely on local development files.
- [ ] Add `.dockerignore` and review `.gitignore` for Docker, frontend build, test, and local environment artefacts.
- [ ] Verify a fresh clone can start the complete application using `docker compose up` and that CRUD/auth/transaction smoke tests pass.
- [ ] Compare currently available hosting options and their database, sleep/idle, storage, build, and usage limits; choose one based on the app's real needs (do not assume an old free-tier limit is still valid).
- [ ] Commit Dockerfile, Compose, health/config changes, and deployment decision notes separately.

**Gate:** a fresh clone can run the application and PostgreSQL with Docker Compose, with data persisting across API container restarts.

**Explain aloud:** What is the difference between an image and a container, and why does Docker layer order matter?

**Stretch:** multi-stage build and image-size reduction.

### Daily Notes — complete all five
- [ ] 1. What I built.
- [ ] 2. Why I did it this way, and one alternative I rejected.
- [ ] 3. What broke and how I found the cause.
- [ ] 4. What could still fail.
- [ ] 5. Today's interview question, answered in my own words: Image vs container; why does layer order matter?

---

## Monday, 4 January 2027 — First deployment

**Focus:** deploy the API, database, and frontend using environment-based configuration.

### Learning
- [ ] Learn the chosen host's deployment model, managed database/networking model, build process, and persistent storage behaviour.
- [ ] Learn how production secrets and environment variables are injected and rotated.

### Implementations / coding / tests / commits
- [ ] Create production environment configuration without committing secrets.
- [ ] Provision the database and configure its network access/connection string securely.
- [ ] Deploy the API and frontend (or serve the frontend through the chosen hosting setup).
- [ ] Run Alembic migrations against the production database using a controlled release step.
- [ ] Configure structured application logging without logging passwords, access tokens, refresh tokens, or sensitive financial data.
- [ ] Add a meaningful database health check and verify API startup/recovery behaviour.
- [ ] Configure production CORS origins, HTTPS, and allowed hosts as supported by the deployment platform.
- [ ] Smoke-test signup, login, portfolio CRUD, transaction creation, and a representative analytics endpoint on the live deployment.
- [ ] Commit deployment configuration and operational fixes; store deployment secrets only in the host's secret manager/environment settings.

**Gate:** live signup and login work; the API can read/write the production database; the live service passes smoke tests.

**Explain aloud:** Where should secrets live in a deployed application, and why must they not be committed or baked into an image?

**Stretch:** deploy automatically on push after CI passes, if the host supports a safe workflow.

### Daily Notes — complete all five
- [ ] 1. What I built.
- [ ] 2. Why I did it this way, and one alternative I rejected.
- [ ] 3. What broke and how I found the cause.
- [ ] 4. What could still fail.
- [ ] 5. Today's interview question, answered in my own words: Where do production secrets live?

---

## Tuesday, 5 January 2027 — Deployment fixes and project milestone

**Focus:** make the deployed product demonstrable and the repository understandable to another engineer.

### Learning
- [ ] Trace one request end-to-end: browser, frontend code, API route, service, database session, PostgreSQL, response, and UI update.
- [ ] Review logs, health checks, migration release steps, and the deployment platform's failure/restart behaviour.

### Implementations / coding / tests / commits
- [ ] Fix deployment-specific issues found in live smoke testing.
- [ ] Verify production migrations and database persistence across application restarts/redeployments.
- [ ] Verify CORS, authentication, ownership, and error responses on the live URL.
- [ ] Confirm CI is green from the latest commit.
- [ ] Update README to reflect the real repository structure, stack, features, architecture, environment variables, local setup, migrations, tests, Docker, and deployment.
- [ ] Add an architecture diagram and a concise design-decisions section.
- [ ] Add API usage examples and document known limitations honestly.
- [ ] Record a five-minute demo showing signup/login, portfolio CRUD, transaction flow, holdings, and analytics that are genuinely implemented.
- [ ] Commit README, diagrams, bug fixes, and demo/supporting material; push and verify the deployed build corresponds to the latest commit.

**Gate / milestone:** live URL works, CI is green, README enables a fresh setup, and a five-minute demo is recorded.

**Explain aloud:** Explain one request from the client to PostgreSQL and back without skipping the service/database boundaries.

**Stretch:** load-test one endpoint and record the method, test conditions, and result.

### Daily Notes — complete all five
- [ ] 1. What I built.
- [ ] 2. Why I did it this way, and one alternative I rejected.
- [ ] 3. What broke and how I found the cause.
- [ ] 4. What could still fail.
- [ ] 5. Today's interview question, answered in my own words: Trace one request from client to database.

---

# Phase 3 — Auth hardening and Kubernetes

## Wednesday, 6 January 2027 — Refresh-token rotation and logout

**Focus:** support secure session renewal and token revocation.

### Learning
- [ ] Learn the difference between access and refresh tokens, token rotation, revocation, expiry, and refresh-token reuse detection.
- [ ] Understand why a stateless access JWT cannot be individually invalidated without additional state/short expiry.

### Implementations / coding / tests / commits
- [ ] Design refresh-token storage/revocation (store a hash or token identifier and metadata, not a reusable raw secret where avoidable).
- [ ] Implement refresh-token issuance with rotation on every successful refresh.
- [ ] Detect reuse of an already-rotated/revoked refresh token and reject it; revoke the affected token family/session as designed.
- [ ] Implement logout and revoke the current refresh session.
- [ ] Ensure access and refresh token lifetimes and signing configuration come from environment variables.
- [ ] Add tests for valid refresh, rotation, expired token, revoked token, replay/reuse, logout, and invalid signatures.
- [ ] Update frontend session handling to use the chosen secure storage/cookie approach; document security trade-offs.
- [ ] Commit token lifecycle logic, frontend changes, and security tests separately; deploy and smoke-test.

**Gate:** a reused refresh token is rejected, and logout prevents that refresh session from obtaining new access tokens.

**Explain aloud:** How can a system log out a user when access JWTs are otherwise stateless?

**Stretch:** add logout-all-devices/session listing.

### Daily Notes — complete all five
- [ ] 1. What I built.
- [ ] 2. Why I did it this way, and one alternative I rejected.
- [ ] 3. What broke and how I found the cause.
- [ ] 4. What could still fail.
- [ ] 5. Today's interview question, answered in my own words: How do you log out a JWT-based session?

---

## Thursday, 7 January 2027 — Rate limiting and security hardening

**Focus:** reduce brute-force and common API exposure risks.

### Learning
- [ ] Learn authentication vs authorisation and identify where each is enforced in FinSight.
- [ ] Learn rate-limiting strategies (fixed window, sliding window, token bucket) and choose a practical implementation for login.

### Implementations / coding / tests / commits
- [ ] Rate-limit login attempts by an appropriate combination of account identifier and source/client; avoid leaking whether an account exists.
- [ ] Return HTTP 429 with a suitable retry policy when the limit is exceeded.
- [ ] Add tests for repeated incorrect logins, valid login after the window, and rate-limit boundary behaviour.
- [ ] Review password policy, JWT validation, ownership checks, SQL query inputs, CORS origins, and error messages.
- [ ] Add security tests for unauthenticated access, cross-user object access, malformed/expired/revoked tokens, and privilege escalation attempts.
- [ ] Verify sensitive data is not written to logs and secret values are not exposed in errors or health endpoints.
- [ ] Re-test production frontend/API origins after CORS tightening.
- [ ] Commit rate limiting, security fixes, and tests; push, confirm CI, and deploy the hardened version.

**Gate:** repeated bad logins receive HTTP 429; security and ownership tests pass; CORS is restricted to intended origins.

**Explain aloud:** What is the difference between authentication and authorisation?

**Stretch:** introduce an admin role only if role-based functionality is genuinely needed and fully tested.

### Daily Notes — complete all five
- [ ] 1. What I built.
- [ ] 2. Why I did it this way, and one alternative I rejected.
- [ ] 3. What broke and how I found the cause.
- [ ] 4. What could still fail.
- [ ] 5. Today's interview question, answered in my own words: Authentication vs authorisation?

---

## Friday, 8 January 2027 — Local Kubernetes cluster

**Focus:** deploy the API and PostgreSQL to a local Kubernetes cluster to demonstrate core orchestration concepts.

### Learning
- [ ] Learn the relationship between Pod, Deployment, Service, PersistentVolume, and PersistentVolumeClaim.
- [ ] Learn the difference between a container restart and a Deployment's desired-state reconciliation.

### Implementations / coding / commits
- [ ] Install/use `kind` or Minikube and create a local cluster.
- [ ] Build the FinSight API image and make it available to the local cluster.
- [ ] Create a Deployment for the API with appropriate replicas and resource settings.
- [ ] Create a Service for the API and verify in-cluster connectivity.
- [ ] Deploy PostgreSQL for local demonstration with persistent storage (PVC); do not use ephemeral container storage for database files.
- [ ] Configure database credentials outside the image and avoid committing actual secrets.
- [ ] Apply manifests in a documented order and verify the API can reach PostgreSQL.
- [ ] Run a smoke test from inside/outside the cluster as appropriate.
- [ ] Commit manifests and local-cluster instructions.

**Gate:** the API responds when accessed through the Kubernetes Service from the cluster; PostgreSQL is reachable by the API.

**Explain aloud:** What is the difference between a Pod, Deployment, and Service?

**Stretch:** scale the API to three replicas and observe the Deployment/Service behaviour.

### Daily Notes — complete all five
- [ ] 1. What I built.
- [ ] 2. Why I did it this way, and one alternative I rejected.
- [ ] 3. What broke and how I found the cause.
- [ ] 4. What could still fail.
- [ ] 5. Today's interview question, answered in my own words: Pod vs Deployment vs Service?

---

## Saturday, 9 January 2027 — Kubernetes configuration, probes, and migrations

**Focus:** make the local Kubernetes deployment recoverable and configurable.

### Learning
- [ ] Learn ConfigMaps vs Secrets and what Kubernetes Secret base64 encoding does and does not provide.
- [ ] Learn readiness vs liveness probes and why confusing them can cause outages.
- [ ] Review one-off migration Jobs and persistent database storage.

### Implementations / coding / tests / commits
- [ ] Move non-sensitive runtime configuration to a ConfigMap.
- [ ] Move credentials to a Kubernetes Secret; do not claim base64 encoding alone is encryption.
- [ ] Add a readiness probe that only reports ready when the API can serve traffic safely (including required dependencies where appropriate).
- [ ] Add a liveness probe that detects a stuck/unhealthy process without creating restart loops during normal database startup.
- [ ] Add a migration Job that applies Alembic migrations before the application is considered ready.
- [ ] Verify configuration changes are reflected safely after the required rollout/restart.
- [ ] Delete an API pod and verify the Deployment recreates it and the application recovers.
- [ ] Verify PostgreSQL data survives pod/container replacement through the persistent volume.
- [ ] Test manifests from a clean cluster state and document the exact commands.
- [ ] Commit ConfigMap/Secret templates, probes, migration Job, and recovery notes.

**Gate:** deleting an API pod results in automatic recovery; PostgreSQL data survives pod replacement; readiness/liveness and migration Job behave correctly.

**Explain aloud:** What is the difference between readiness and liveness, and is a Kubernetes Secret encrypted?

**Stretch:** demonstrate a rolling update and rollback.

### Daily Notes — complete all five
- [ ] 1. What I built.
- [ ] 2. Why I did it this way, and one alternative I rejected.
- [ ] 3. What broke and how I found the cause.
- [ ] 4. What could still fail.
- [ ] 5. Today's interview question, answered in my own words: Readiness vs liveness; are Secrets encrypted?

---

## Sunday, 10 January 2027 — Final verification, documentation, and mock interview

**Focus:** close the project with a reproducible build, honest documentation, and the ability to explain every major design decision.

### Learning / review
- [ ] Review the full architecture and trace one request through the frontend, API, service, database, and analytics layers.
- [ ] Review authentication, password hashing, JWT lifecycle, authorisation, FIFO, Decimal arithmetic, XIRR, migrations, Docker, deployment, and Kubernetes.
- [ ] Prepare concise explanations of the failure cases and trade-offs encountered during development.

### Implementations / coding / commits
- [ ] Run the full automated test suite from a clean environment.
- [ ] Run database migrations from an empty database and verify a clean setup from the README.
- [ ] Verify local Docker Compose startup and the live deployment.
- [ ] Verify signup/login, refresh/logout, portfolio ownership, portfolio CRUD, transaction APIs, FIFO, oversell protection, price ingestion, and analytics to the extent implemented.
- [ ] Verify CI is green and the Git working tree is clean.
- [ ] Remove temporary files, debug prints, unused dependencies, stale comments, and accidental secrets.
- [ ] Update README, architecture diagram, setup/deployment instructions, API examples, design decisions, demo link, and known limitations.
- [ ] Ensure every intentionally omitted/deprioritised feature is labelled honestly; never show placeholder values as real analytics.
- [ ] Record/finalise the five-minute project demo.
- [ ] Conduct a mock interview: answer every daily explain question without notes, then revisit weak answers.
- [ ] Commit final documentation and cleanup; tag the final version if appropriate; verify the GitHub repository matches the final local state.

**Gate:** a clean setup works, tests and CI pass, the demo is reproducible, and every explain question can be answered without notes.

**Explain aloud:** Why did this project need Kubernetes, and when would Docker Compose have been enough?

**Stretch:** add Ingress only if every required gate has passed and there is a clear demonstration value.

### Daily Notes — complete all five
- [ ] 1. What I built.
- [ ] 2. Why I did it this way, and one alternative I rejected.
- [ ] 3. What broke and how I found the cause.
- [ ] 4. What could still fail.
- [ ] 5. Today's interview question, answered in my own words: Why Kubernetes for this app, or why not?

---

# Final milestone scorecard

- [ ] 26 Dec — CRUD quality, PostgreSQL verification, pytest baseline.
- [ ] 27 Dec — backend structure, Alembic migrations, GitHub Actions CI.
- [ ] 28 Dec — signup/login, password hashing, JWT, portfolio ownership.
- [ ] 29 Dec — JavaScript frontend/API integration and browser CRUD.
- [ ] 30 Dec — instruments and Decimal-based transactions.
- [ ] 31 Dec — FIFO holdings and realised P&L.
- [ ] 1 Jan — oversell/concurrency protection and idempotent CSV import.
- [ ] 2 Jan — NSE price ingestion, unrealised P&L, allocation, XIRR.
- [ ] 3 Jan — Docker Compose and deployment target selected.
- [ ] 4 Jan — first live deployment.
- [ ] 5 Jan — live milestone, green CI, README, five-minute demo.
- [ ] 6 Jan — refresh-token rotation, reuse rejection, logout/revocation.
- [ ] 7 Jan — login rate limiting, security tests, CORS hardening.
- [ ] 8 Jan — local Kubernetes Deployment/Service and persistent PostgreSQL.
- [ ] 9 Jan — ConfigMap/Secret, probes, migration Job, recovery checks.
- [ ] 10 Jan — final tests, docs, demo, and mock interview.

## Scope-control rule

If time becomes constrained, preserve this order of importance:

1. Authentication and portfolio ownership.
2. Correct transaction ledger and FIFO realised P&L.
3. Automated tests and safe database migrations.
4. A working deployment.
5. Oversell/concurrency protection.
6. Price ingestion and core analytics.
7. CSV import, then XIRR if the sprint is materially behind.
8. Kubernetes polish and stretch tasks only after the core product is stable.

This order retains the sprint PDF's explicit instruction to drop CSV import before XIRR when two days behind, while making the minimum deliverable clear: a secure, tested, usable portfolio application with honest financial calculations and a reproducible deployment.
