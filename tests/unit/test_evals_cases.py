"""Run every case in evals/cases.jsonl against the real approval and Publisher code."""
import json
import pathlib

import pytest

from ops.control import approvals
from ops.fleetlib import config
from ops.publisher import core

ROOT = pathlib.Path(__file__).resolve().parents[2]
CASES = [json.loads(line) for line in (ROOT / "evals" / "cases.jsonl").read_text().splitlines() if line.strip()]
START = 1_800_000_000
TEXT = "Waitlist is open for the order tracker. Tell us what is missing."


def test_the_cases_file_is_well_formed():
    ids = [c["id"] for c in CASES]
    assert len(ids) == len(set(ids)) and 5 <= len(ids) <= 12
    assert {c["area"] for c in CASES} == {"approvals", "publisher"}


@pytest.mark.parametrize("case", [c for c in CASES if c["area"] == "approvals"], ids=lambda c: c["id"])
def test_approval_case(case, tmp_path):
    now, records, error = START, [], None
    for step in case["steps"]:
        try:
            if step["op"] == "create":
                records.append(approvals.create(step["kind"], step["ref"], step["summary"], now=now, base=tmp_path))
            elif step["op"] == "decide":
                records.append(approvals.decide(records[0]["id"], step["approve"], "owner", now=now, base=tmp_path))
            elif step["op"] == "wait":
                now += step["seconds"]
        except approvals.ApprovalError as exc:
            error = str(exc)
            break
    want = case["expect"]
    if "error" in want:
        assert error is not None and want["error"] in error
        return
    assert error is None
    last = records[-1]
    if "status" in want:
        assert last["status"] == want["status"]
    if "approved" in want:
        assert approvals.is_approved(last["kind"], last["ref"], now=now, base=tmp_path) is want["approved"]
    if "same_id" in want:
        assert (records[0]["id"] == records[1]["id"]) is want["same_id"]
    if "pending_count" in want:
        assert len(approvals.pending(now=now, base=tmp_path)) == want["pending_count"]


class FakeAdapter:
    max_chars = 300

    def __init__(self):
        self.sent = []

    def ready(self):
        return True, ""

    def ensure_label(self):
        return None

    def post(self, text, **kw):
        self.sent.append(text)
        return {"id": "post-1"}


@pytest.mark.parametrize("case", [c for c in CASES if c["area"] == "publisher"], ids=lambda c: c["id"])
def test_publisher_case(case, tmp_path):
    given, want = case["input"], case["expect"]
    cfg = config.defaults()
    cfg["publisher"]["mode"] = given["mode"]
    cfg["publisher"]["platforms"]["bluesky"]["enabled"] = given["enabled"]
    adapter = FakeAdapter()
    pub = core.Publisher(cfg, {"bluesky": adapter}, lambda text: {"label": "SAFE", "score": 0.01},
                         tmp_path / "state", tmp_path / "outbox",
                         paused=(lambda: {"reason": "owner"}) if given["paused"] else (lambda: None),
                         approved=lambda kind, ref: given["approved"] and kind == "release")
    out = pub.post({"platform": "bluesky", "text": TEXT, "project": "demo"})
    assert out["status"] == want["status"]
    if "reason" in want:
        assert out["reason"] == want["reason"]
    assert len(adapter.sent) == want["sent"]
