# SCOPE.md

What the fleet may do, what it must never do, and which steps need a human yes.
The locked rules in `core/RULES.md` hold the full list. This page is the short form.

## The fleet may

- Search the web and read public pages through the reader and the injection screen.
- Pick a niche, plan a product, write code and run tests in its sandbox.
- Write drafts of posts and replies. In dry-run they go to the outbox file only.
- Open branches named `agent/`, then the agent name, then the topic. The merger checks each change.
- Send the daily brief to the owner.

## The fleet must never

- Spend money, add a payment method or pick a paid plan.
- Create accounts, solve CAPTCHAs or get past bot checks.
- Change the locked core or a protected path from an agent branch.
- Read a secret it does not own. Each secret has one reader service.
- Post fake reviews, fake numbers or claims to be human. The honesty filter blocks them.
- Post to X or Reddit. Those adapters stay off.

## Steps that need a human yes

| Step | Gate in the code |
| --- | --- |
| Live post or reply | `release` approval for the project, checked in `ops/publisher/core.py` |
| Live deploy | `release` approval for the project, checked in `ops/deployer/core.py` |
| Build a spec | `spec` approval. Agents read its status. No code gate checks it |
| Install a tool or skill | `install` approval. Agents read its status. The merger scans the change but does not check the approval |
| Sync the public copy | `public_sync` approval. The owner runs `fleetctl public export` by hand |
| Leave dry-run | The owner changes `publisher.mode` or `deployer.mode` |
| Use a model provider | `fleetctl router approve NAME` by the owner |

A pending approval expires after 72 hours. A pause or a stop blocks the Publisher, the Deployer and the merger.

## Known gaps

- One `release` approval covers every later post and deploy of that project. There is no approval for each post.
- The `spec` and `install` approvals are not checked in code. Only `release` is a hard gate.
- An approval cannot be revoked. The owner must pause the fleet, turn the platform off or edit the approval file.
