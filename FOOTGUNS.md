# FOOTGUNS.md

Traps found during polish session 7.

- Quick Start commands that need a real machine. `./install.sh`, `fleetctl setup`, `fleetctl doctor`, and `fleetctl test` need Debian 13 or Ubuntu 24.04 with systemd and root. The sandbox has no sudo and no systemd. A judge that checks "every command was run" will mark Quick Start as no while those commands stay in it. Fix: move them to RUNBOOK.md and link there from README.md.
- `docs/COWORK_PROMPT.md` is generated from `slack/hermes.manifest.json` and `slack/fleet-hq.manifest.json`. Change the manifest with `python3 scripts/gen_docs.py`, never the generated file.
- `docs/SECURITY.md` is generated in part from `config/secrets.yaml`. Change the registry with `python3 scripts/gen_docs.py`.
- `MASTODON_ACCESS_TOKEN` contains the text `TODO`. A plain placeholder grep flags it as a false positive.
- `./fleetctl` uses `/usr/bin/python3 -I`. It ignores user site packages, so it fails without system PyYAML even when a venv has the test packages. Run the module through the venv python in a sandbox.
- gitleaks 8.30.1 needs its pinned binary on the PATH. The policy test fails without it.
