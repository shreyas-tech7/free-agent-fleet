# PROJECT_CONTEXT.md

## Purpose

free-agent-fleet is the public copy of a fleet of AI agents that runs a small online business on one Linux machine.
The agents find a customer pain, build a product, market it and learn from feedback.
It spends no money and uses free plans only.

## Stack

- Python 3 services under systemd, on Debian 13 or Ubuntu 24.04.
- Hermes Agent runs the agents. Each agent is one Hermes profile.
- OmniRoute is the model router, with LiteLLM as the fallback. Free model plans only.
- SearXNG and Crawl4AI read the web. An injection screen checks outside text first.
- n8n runs workflows. Slack, Telegram and Discord carry owner commands and approvals.
- Tests: pytest. Secret scan: gitleaks 8.30.1.

## Where things live

- Agent roles: `agents/<name>/SOUL.md` and `agent.yaml`.
- Locked rules and policy tests: `core/`.
- Services: `ops/`. The command line is `ops/fleetctl/`.
- Approvals: `ops/control/approvals.py`. The Publisher and the Deployer call it.
- Installer: `install.sh` and `install/`.
- Docs: `docs/`. Decisions of this repository: `DECISIONS.md`.

## How this repository changes

The tree comes from an export of a private repository. A new export replaces most files.
Files that only this repository has (DECISIONS.md, PROJECT_CONTEXT.md, RUNBOOK.md, SCOPE.md, evals, CI) must also go into that export, or the next sync removes them.

## Current state (2026-12-02)

- main holds the export of 2026-11-16. PR 1 (sync/2026-11-18) is open and not merged.
- The test suites pass when run as a normal user with gitleaks on the PATH.
- There was no CI on GitHub before this cleanup. The cleanup adds `.github/workflows/ci.yml`.

## Next work

1. Merge or close PR 1, then sync the newer export.
2. Add a way for the owner to revoke an approval.
3. Put the cleanup files into the export so the next sync keeps them.
