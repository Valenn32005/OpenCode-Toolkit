#!/usr/bin/env python3

import json
import os
import urllib.request
from datetime import datetime
from pathlib import Path


DEADLINE = datetime.fromisoformat("2026-03-26T12:00:00-03:00")


def parse_iso8601(value: str) -> datetime:
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def fetch_run_created_at() -> datetime:
    repository = os.environ["GITHUB_REPOSITORY"]
    run_id = os.environ["GITHUB_RUN_ID"]
    token = os.environ["GITHUB_TOKEN"]
    url = f"https://api.github.com/repos/{repository}/actions/runs/{run_id}"
    request = urllib.request.Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {token}",
            "X-GitHub-Api-Version": "2022-11-28",
        },
    )

    with urllib.request.urlopen(request) as response:
        payload = json.load(response)

    return parse_iso8601(payload["created_at"])


def main() -> None:
    event_name = os.environ.get("GITHUB_EVENT_NAME", "")
    ref = os.environ.get("GITHUB_REF", "")

    if event_name != "push":
        return

    if ref == "refs/heads/main":
        return

    if ref != "refs/heads/actividad-01":
        raise SystemExit(f"unexpected ref for activity 1 workflow: {ref}")

    received_at = fetch_run_created_at()
    if received_at > DEADLINE:
        raise SystemExit(
            "deadline exceeded: "
            f"push received at {received_at.isoformat()} and deadline is {DEADLINE.isoformat()}"
        )

    event_path = Path(os.environ["GITHUB_EVENT_PATH"])
    payload = json.loads(event_path.read_text())
    if payload.get("ref") != "refs/heads/actividad-01":
        raise SystemExit("push must target refs/heads/actividad-01")


if __name__ == "__main__":
    main()
