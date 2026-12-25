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

- Agent roles: the `SOUL.md` and `agent.yaml` files in each folder under `agents/`.
- Locked rules and policy tests: `core/`.
- Services: `ops/`. The command line is `ops/fleetctl/`.
- Approvals: `ops/control/approvals.py`. The Publisher and the Deployer call it.
- Installer: `install.sh` and `install/`.
- Docs: `docs/`. Decisions of this repository: `DECISIONS.md`.

## How this repository changes

The tree comes from an export of a private repository. A new export replaces most files.
Files that only this repository has (DECISIONS.md, PROJECT_CONTEXT.md, RUNBOOK.md, SCOPE.md, evals, CI) must also go into that export, or the next sync removes them.

## Current state (2026-12-25)

- main holds the export of 2026-11-18. PR 1 is merged.
- The test suites pass when run as a normal user with gitleaks on the PATH.
- CI runs `.github/workflows/ci.yml` on every push and pull request.

## Next work

1. Sync the newer export, and put these cleanup files into it.
2. Add a way for the owner to revoke an approval.
