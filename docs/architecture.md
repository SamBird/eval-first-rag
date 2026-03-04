# Architecture Overview

This repository follows an **evaluation-first** architecture for Retrieval-Augmented Generation (RAG).

## Principles

1. **Evaluations lead implementation**: Every retrieval or generation improvement should be backed by measurable tests and metrics.
2. **Thin API layer**: `app/main.py` exposes service endpoints while orchestration and domain logic can evolve behind it.
3. **Config-driven behavior**: Runtime behavior is configured via environment variables in `app/config.py`.
4. **CI as quality gate**: Linting and tests run automatically on push and pull requests.

## Initial Components

- FastAPI service with health and query stub endpoints.
- Pytest test suite for API contract validation.
- Ruff linting for consistent style and quality.
- GitHub Actions workflow to enforce baseline quality checks.
