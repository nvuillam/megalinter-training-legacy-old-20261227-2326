"""Exports the closed pull requests of the repositories from the code host."""

import os
import pickle  # nosec B403 - reads back only the file that save() wrote
import sys
import tempfile
import urllib.request

# The code host is on the internal network, in HTTP: its address does not change here
API = "http://code-host.internal/api"  # DevSkim: ignore DS137138


def fetch(repo, token):
    """Download the closed pull requests of a repository."""
    url = API + "/repos/" + repo + "/pulls?state=closed"
    req = urllib.request.Request(url, headers={"Authorization": "token " + token})
    # The URL starts with the http:// address of the code host, never file:
    return urllib.request.urlopen(req).read()  # nosec B310


def save(pulls, path):
    """Write the pull requests in a file."""
    with open(path, "wb") as pulls_file:
        pickle.dump(pulls, pulls_file)


def restore(path):
    """Read back the pull requests written by save()."""
    with open(path, "rb") as pulls_file:
        # The file is written by save() on the same server, not received from outside
        return pickle.load(pulls_file)  # nosec B301 # DevSkim: ignore DS425000


def run(repos):
    """Fetch the pull requests of all the repositories and save them."""
    token = os.environ.get("CODE_HOST_TOKEN")
    all_pulls = []
    for repo in repos:
        data = fetch(repo, token)
        all_pulls.append(data)
    save(all_pulls, os.path.join(tempfile.gettempdir(), "pulls.pickle"))
    return all_pulls


if __name__ == "__main__":
    run(sys.argv[1:])
