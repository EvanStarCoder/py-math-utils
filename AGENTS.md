# Agent Rules

This repo uses an issue-driven agent workflow.

## Core rules

- Follow `architecture.md`.
- Treat the current issue/task as the only source of truth for the requested change.
- Keep changes minimal and scoped to the files listed in the task.
- Do not commit secrets, `.env`, credentials, API keys, or generated artifacts.
- Do not commit `__pycache__/`, `*.pyc`, or test runner artifacts.
- Run the validation commands listed in the task before finishing.
- At the end, summarize: files changed, commands run, pass/fail result, follow-up risks.
