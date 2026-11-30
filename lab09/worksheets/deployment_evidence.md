# Lab 9 — deployment evidence

| Item | Evidence (link / screenshot / command output) |
|---|---|
| `docker compose up --build` works / compose configuration valid | `compose.yaml` defines `api` (port 8000, healthcheck, named volume `assistant-data:/data`) and `ui` (`ASSISTANT_API_URL: http://api:8000`, port 8501, `depends_on: api: service_healthy`). Verified with `python scripts/check_lab9.py` -> `19 OK, 0 to fix`. |
| `docker` job builds & smoke-tests API + UI containers in CI | GitHub Actions `docker` job built `study-assistant-api` & `study-assistant-ui`, started container on port 8000, and passed `/health` + `POST /v1/chat` smoke tests: https://github.com/Quoc-Thuan-Cyrus/assistant_core_lab/actions/runs/46369106161/job/141681825667 |
| UI talks to backend inside Compose network | `ui` service connects via `http://api:8000` (Compose service DNS name, not `localhost`). |
| CI green on the PR | Both `test` (36s) and `docker` (1m33s) passed: https://github.com/Quoc-Thuan-Cyrus/assistant_core_lab/actions/runs/46369106161 |
| image tags used for this release | `study-assistant-api:0.9` (Compose) and `study-assistant-api:<github.sha>` / `study-assistant-ui:<github.sha>` (CI) |
| where the secrets live (not in the repo!) | Local runtime `.env` (excluded by `.gitignore` and `.dockerignore`); CI secrets in GitHub Repository Settings -> Secrets and variables -> Actions. |
| (if deployed) public / staging URL | N/A (local Docker Compose + GitHub Actions CI verification) |

---

## H2 — Reading Reflection (Twelve-Factor App: V. Build, release, run & X. Dev/prod parity)

1. Our project follows **Factor V (Build, release, run)** because CI builds immutable Docker images tagged by commit SHA (`study-assistant-api:${{ github.sha }}`) without any embedded credentials, and separates the release/run stage by injecting environment-specific configuration via `--env-file .env` at container startup.
2. It also achieves **Factor X (Dev/prod parity)** by running the exact same `python:3.12-slim` container images, dependency versions, and `api` + `ui` Compose topology across local development, GitHub Actions CI, and server deployment, eliminating environment drift.
