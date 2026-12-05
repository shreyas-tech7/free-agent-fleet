# RUNBOOK.md

This is the short form. The full runbook is `docs/RUNBOOK.md`.
Run each command as your own user. `fleetctl` asks for `sudo` when it needs it.

## Start

```bash
./install.sh            # first time only. Safe to run twice
fleetctl setup          # add keys step by step
fleetctl resume         # the fleet starts paused until a model key exists
fleetctl start          # start every service after a stop
```

## Stop

```bash
fleetctl pause          # stop new work. Running work ends at its next step
fleetctl stop           # hard stop of every fleet service. The control bot keeps running
```

## Deploy a code change

```bash
./fleetctl test         # all three suites must pass
fleetctl pause
fleetctl update         # the change goes through the merger gates
fleetctl resume
```

## Roll back

The merger rolls back by itself when the health check fails. To undo a merged change by hand:

```bash
sudo git -C /opt/agent-fleet/repo log --oneline -10
sudo git -C /opt/agent-fleet/repo revert -m 1 MERGE_COMMIT
fleetctl doctor
```

On GitHub, revert the merge commit of the pull request.

## Check health

```bash
fleetctl doctor         # every line must say OK or WAITING_FOR_KEYS
fleetctl status         # services, pause state, keys, budget, active project
fleetctl logs NAME -n 50
```

## Rotate a key (the owner does this)

1. Revoke the old key on the page of the provider. `fleetctl revoke-checklist` lists each page.
2. Make a new key on the same page.
3. Run `fleetctl secret set NAME` and type the value. The value stays hidden.
4. Run `fleetctl secret check`.
5. Make new local tokens with `fleetctl secret rotate PUBLISHER_API_TOKEN` and the other local tokens.

## Common errors

| Sign | What to do |
| --- | --- |
| `doctor` shows FAIL | Run `fleetctl logs NAME`. Then restart the unit `agent-fleet-NAME`. |
| `fleetctl resume` refuses | The fleet waits for a model key. Run `fleetctl setup`. |
| A post is not sent | The Publisher is in dry-run, or the project has no `release` approval. Look in the outbox folder. |
| Tests fail with `no such user: 'fleetops'` | You ran the tests as root. Run them as a normal user. |
| Tests fail with `gitleaks is not installed` | Put gitleaks 8.30.1 on the PATH. |
