#!/usr/bin/env python3
"""Create or update the standard labels (labels.json) in GitHub repositories.

Usage:
  python3 scripts/sync_labels.py OWNER/REPO [OWNER/REPO ...]
  python3 scripts/sync_labels.py --mine      every repository you own

Needs the GitHub CLI (gh), signed in. It uses the REST API only and never
deletes a label: labels that aren't in labels.json are left alone.
"""
import json
import pathlib
import subprocess
import sys

LABELS = json.loads((pathlib.Path(__file__).resolve().parents[1] / "labels.json").read_text())


def gh(*args):
    result = subprocess.run(["gh", "api", *args], capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or result.stdout.strip())
    return result.stdout


def my_repos():
    out = gh("user/repos", "--paginate", "-f", "affiliation=owner", "-X", "GET",
             "--jq", ".[] | select(.archived | not) | .full_name")
    return [line for line in out.splitlines() if line]


def sync(repo):
    have = {label["name"] for label in json.loads(gh(f"repos/{repo}/labels", "--paginate") or "[]")}
    for label in LABELS:
        name, color, desc = label["name"], label["color"], label["description"]
        if name in have:
            gh("-X", "PATCH", f"repos/{repo}/labels/{name}", "-f", f"color={color}", "-f", f"description={desc}")
            print(f"{repo}: updated {name}")
        else:
            gh("-X", "POST", f"repos/{repo}/labels", "-f", f"name={name}", "-f", f"color={color}", "-f", f"description={desc}")
            print(f"{repo}: created {name}")


def main(argv):
    if not argv:
        print(__doc__)
        return 1
    repos = my_repos() if argv == ["--mine"] else argv
    failed = 0
    for repo in repos:
        try:
            sync(repo)
        except RuntimeError as err:
            failed += 1
            print(f"{repo}: failed: {err}", file=sys.stderr)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
