"""Computes the average waiting time before the first review of the pull requests."""

import datetime
import json
import os
import sys

DEBUG = True


def load(path):
    """Read the exported pull requests."""
    with open(path, encoding="utf-8") as pulls_file:
        data = json.loads(pulls_file.read())
    return data


def hours_between(start, end):
    """Number of hours from start to end."""
    return (end - start).total_seconds() / 3600


def compute(pulls):
    """Average waiting time in hours, for each repository."""
    result = {}
    for pull in pulls:
        if pull["first_review"] is None:
            continue
        created = datetime.datetime.strptime(pull["created"], "%Y-%m-%dT%H:%M:%SZ")
        reviewed = datetime.datetime.strptime(
            pull["first_review"], "%Y-%m-%dT%H:%M:%SZ"
        )
        repo = pull["repo"]
        if repo not in result:
            result[repo] = []
        result[repo].append(hours_between(created, reviewed))
    averages = {}
    for repo, waits in result.items():
        averages[repo] = sum(waits) / len(waits)
    return averages


def export(averages, target):
    """Write the averages in the target folder."""
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "averages.json"), "w", encoding="utf-8") as out:
        out.write(json.dumps(averages))


def main():
    """Entry point: the exported pull requests, then the target folder."""
    try:
        pulls = load(sys.argv[1])
    except (OSError, ValueError):
        print("cannot read pulls")
        return 1
    averages = compute(pulls)
    export(averages, sys.argv[2])
    if DEBUG:
        print(averages)
    return 0


if __name__ == "__main__":
    sys.exit(main())
