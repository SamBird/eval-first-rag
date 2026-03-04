# AI Agent Governance

This project follows an **evaluation-first RAG philosophy**. Agents working here must prioritize measurable quality and safe iteration.

## Core Rules

1. **Evaluation before expansion**
   - Do not add major retrieval/generation behavior without introducing or updating tests/evaluation coverage first.
2. **Contract stability**
   - Keep public API behavior explicit and tested.
   - If endpoint contracts change, update tests and docs in the same change.
3. **Small, reviewable changes**
   - Prefer focused commits and clear pull request descriptions.
4. **CI must stay green**
   - Run lint and tests locally before proposing changes.
5. **Document assumptions**
   - Capture architecture and design assumptions under `docs/`.
6. **Security and privacy mindful**
   - Avoid hardcoding secrets; prefer environment-based config.

## Workflow Expectations for Agents

- Start from a branch dedicated to the task.
- Add/adjust tests for behavior changes.
- Run `make lint` and `make test` before commit.
- Use conventional commits.
- Open pull requests as draft when work is foundational or expected to iterate.
