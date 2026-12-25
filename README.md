# free-agent-fleet

free-agent-fleet is a small online business that runs itself on one Linux machine, for $0. It is for one owner who wants seven AI agents to find a customer pain, build a product, market it, talk to customers, and learn from feedback. You stay in charge. The fleet asks before it ships, posts, or installs anything. A kill switch stops it at once.

The fleet is built on [Hermes Agent](https://github.com/NousResearch/hermes-agent). It uses free model tiers, a self-hosted search engine, and the free plan of Cloudflare. It needs no credit card.

> Status: early. It runs end to end with a mock model and in dry-run mode. Real models, real posts, and real deploys need keys that you add yourself. Read [SECURITY.md](SECURITY.md) first.

## What it does

- **Finds a pain.** The research agent reads Hacker News, Stack Exchange, GitHub issues, and public pages. It scores each idea on pain, proof of payment, reachable buyers, build effort, competitors, and legal risk.
- **Builds the product.** The build agent writes a small app for Cloudflare Workers and Pages. It writes tests first. It deploys only through a plain-code Deployer that checks the free-plan rules.
- **Markets it.** The marketing agent writes the copy and the posts. A plain-code Publisher holds the social tokens, checks honesty rules, and sends the post. Agents never hold a token.
- **Talks to customers.** The feedback agent reads quarantined messages and answers only from an approved FAQ. It turns what it learns into tickets.
- **Improves itself.** The improver agent reviews traces each week and opens changes. A merger runs every gate before a change goes live.
- **Reports to you.** A daily brief of 150 words or fewer arrives by chat and email. It lists what was achieved, what is next, the limits, and what you can do.

## What it costs

$0. The fleet refuses any paid model in code (`ops/router/freeonly.py`) and a policy test checks it. You add no payment method anywhere.

Free tiers change, and some come with strings:

- Some free tiers may use your prompts to improve their products.
- Some free tiers forbid commercial use. NVIDIA and Cohere are marked development only.
- Free limits are small. The fleet slows down at 80 percent of a daily limit.

Read the terms of each provider before you run a business on it. Links are in `config/router/combos.yaml`. The command `fleetctl router approve PROVIDER` makes you confirm that you read them. The fleet rules forbid sending customer data to a provider that may train on prompts.

## What you need

- A Debian 12 or newer, or Ubuntu 22.04 or newer, machine on x86-64 or arm64 (`install.sh`). Apply the stricter preflight in `AGENTS.md`: Debian 13 or Ubuntu 24.04. It stays on 24 hours a day with a wired network.
- At least 4 GB of RAM (`AGENTS.md`, setup step 1). A local model needs 8 GB or more ([docs/PROVIDERS.md](docs/PROVIDERS.md), `grep -n '8 GB' docs/PROVIDERS.md`).
- Free disk space for the pinned Docker images and the backup folder.
- A free API key from one model provider. See [docs/PROVIDERS.md](docs/PROVIDERS.md).
- One chat app for the control bot: Slack, Telegram, or Discord.

## Quick start

### Prerequisites

- A machine that meets the list in [What you need](#what-you-need).
- Git, curl, and a normal Linux login. The installer asks for sudo once.
- Python 3, PyYAML, jsonschema, pytest, and gitleaks 8.30.1 on the PATH for the test check.

### Check the clone (no root)

Run these commands on any Linux machine.

```bash
git clone https://github.com/shreyas-tech7/free-agent-fleet.git
cd free-agent-fleet
python3 -B -m pytest -m "not deployed" core/tests/policy tests/unit tests/injection
```

Output on this repository:

```text
2070 passed, 52 skipped in 426.75s (0:07:06)
```

### Install on the machine (needs sudo and systemd)

Run these commands in order on the target machine. The preflight in `AGENTS.md` stops on anything older than Debian 13 or Ubuntu 24.04. The sandbox that ran the check above cannot run these steps.

```bash
./install.sh
fleetctl setup
fleetctl doctor
fleetctl test
```

`./install.sh` is safe to run twice. It pins every version, uses only official sources, and never asks for a key. It checks the OS, systemd, and internet access first, and it records the RAM tier. `fleetctl setup` is a guided wizard. It takes one free provider key, one chat app, and the n8n owner account. Keys go in with hidden input and are never printed.

The doctor checks every part. Every part reports OK or WAITING_FOR_KEYS. The fleet stays idle until a model key exists.

If you use an AI coding agent, give it [docs/PROMPT_FOR_YOUR_AGENT.md](docs/PROMPT_FOR_YOUR_AGENT.md). It does the setup with you and stops only for steps that need your hands.

## How it fits together

```mermaid
flowchart TB
  owner([You]) -- chat and email --> bot[Control bot]
  bot -- pause, stop, approve --> fleet
  subgraph fleet [Agent fleet]
    orch[Orchestrator] --- research[Research]
    orch --- build[Build]
    orch --- marketing[Marketing]
    orch --- feedback[Feedback]
    orch --- security[Security]
    orch --- improver[Improver]
  end
  fleet -- model calls --> router[Model router]
  router --> free[(Free model tiers)]
  fleet -- tools over MCP --> n8n[n8n workflows]
  research --> search[SearXNG and page reader]
  search --> guard{{Injection screen}}
  feedback --> guard
  marketing -- ask to post --> pub[Publisher]
  build -- ask to deploy --> dep[Deployer]
  pub -- dry-run by default --> social[(Social platforms)]
  dep -- dry-run by default --> cf[(Cloudflare free plan)]
  fleet -- branch --> merger[Merger and gates]
  merger -- merge and deploy --> live[Live system]
```

The agents run as Hermes profiles in a Docker sandbox. Plain-code services hold every secret and every outside action. The agents hold none.

## The safety model

- **Dry-run by default.** The Publisher and the Deployer write what they would do. Nothing leaves the machine until you turn dry-run off and approve a release.
- **Injection screen.** All outside text goes through a local classifier before an agent reads it. A blocked item never reaches an agent.
- **Rule of Two.** No agent may read untrusted text, hold sensitive access, and take outside actions at the same time. A test enforces it.
- **Owner approvals.** You approve each product spec, each release, each install, and each sync of this public repository.
- **Install gate.** Every new skill or tool goes through owner and name checks, license checks, scanners, and a sandbox trial before it is pinned to a commit.
- **Tool catalog.** `config/catalog.yaml` rates each outside tool as adopt, trial, watch, or reject. Agents never request a rejected tool, and a rating is never an approval.
- **Locked core.** The rules, the policy tests, the kill switch, and the Hermes managed config are owned by root. The fleet cannot change them.
- **Merger.** Every change from an agent passes tests, scanners, and policy gates in a throwaway container with no network. A failed health check rolls the change back.
- **Kill switch.** `fleetctl pause`, `fleetctl stop`, and `fleetctl revoke-checklist`. The control bot lives outside the fleet, so `/stop` cannot stop it.

## Commands

| Command | What it does |
|---|---|
| `fleetctl status` | What runs, the pause state, keys, budget, and the active project |
| `fleetctl doctor` | Checks every part. Exit 0 when all are OK or waiting for keys |
| `fleetctl test` | Runs the policy, unit, and injection tests |
| `fleetctl pause` and `fleetctl resume` | Stop new work, and start it again |
| `fleetctl stop` and `fleetctl start` | Stop and start every service |
| `fleetctl secret set NAME` | Save one key with hidden input |
| `fleetctl brief --now` | Make the daily brief now |
| `fleetctl n8n selftest` | Test the workflow links, with owner messages held back |
| `fleetctl update` | Bring new code in through the merger gates |
| `fleetctl catalog list` | The rated list of outside tools and skill sources, with the reason for each rating |

## Documents

- [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md): the parts and how they talk
- [docs/RUNBOOK.md](docs/RUNBOOK.md): pause, stop, revoke, roll back, pivot, update, uninstall
- [docs/SECURITY.md](docs/SECURITY.md): which service reads which secret
- [SECURITY.md](SECURITY.md): how to report a vulnerability
- [docs/PROVIDERS.md](docs/PROVIDERS.md): free model providers and their limits
- [docs/SLACK.md](docs/SLACK.md): Slack setup
- [docs/N8N.md](docs/N8N.md): the workflow engine
- [CONTRIBUTING.md](CONTRIBUTING.md) and [THIRD_PARTY.md](THIRD_PARTY.md)

## Test

Run the tests as a normal user, not as root.

```bash
fleetctl test
python3 -B -m pytest -m "not deployed" core/tests/policy tests/unit tests/injection
```

The tests need Python 3, PyYAML, jsonschema, pytest, and gitleaks 8.30.1 on the PATH. CI runs Python 3.13 with the hash-locked packages in `vendor/gate-test-requirements.txt` (`.github/workflows/ci.yml`).
CI runs the same tests on every push and pull request.

## Deploy

There is no build step. `./install.sh` installs the tree on the machine.
A later change goes in with `fleetctl update`, which runs the merger gates. See `RUNBOOK.md`.

## Environment variables

Secrets do not go in a `.env` file. `fleetctl secret set NAME` writes each one to the file that its service reads.
`.env.example` lists every secret name with a placeholder. It is generated from `config/secrets.yaml`.

## Folder map

- `agents/`: the role and tools of each agent.
- `core/`: the locked core with the rules, policy tests, and kill switch.
- `ops/`: every service and the `fleetctl` command line.
- `config/`, `systemd/`, `install/`: config, unit files, and the installer.
- `skills/`, `vendor/`: vendored skills and pinned software.
- `tests/`: unit and injection tests.
- `evals/cases.jsonl`: behaviour cases for approvals and the Publisher gates.
- `docs/`: architecture, security, runbook, and providers.

## Known issues

- An approval cannot be revoked. One `release` approval covers every later post and deploy of a project.
- The `spec` and `install` approvals are not checked in code.
- Tests run as root fail, because the code then tries to change file owners.

## Check the numbers in this README

- Seven agents: `ls agents | wc -l` prints 7.
- 150 words for the daily brief: `grep -n 'max_words=150' ops/briefing/render.py` shows the default.
- $0 only: `grep -n 'def is_free' ops/router/freeonly.py` and the policy test `core/tests/policy/test_router_free_only.py`.
- gitleaks 8.30.1: `grep GITLEAKS_VERSION vendor/pins.env` prints 8.30.1.
- 80 percent slowdown: `grep -n 'slowdown_percent' config/fleet.example.yaml ops/quota/tracker.py`.
- 8 GB for a local model: `grep -n '8 GB' docs/PROVIDERS.md`.
- OS support: `grep -n 'Debian' install.sh` and `grep -n 'Debian 13' AGENTS.md`.
- Three test suites: `grep -n 'SUITES = ' ops/fleetctl/testcmd.py` lists policy, unit, and injection.

## License

MIT. See [LICENSE](LICENSE). The parts that this project installs have their own licenses. See [THIRD_PARTY.md](THIRD_PARTY.md).
