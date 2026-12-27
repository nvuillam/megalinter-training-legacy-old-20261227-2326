# reviewer-stats

> **Fictional story and code.** The practice project of the free
> [MegaLinter training](https://oxsecurity.github.io/megalinter-training/), Level 3.

reviewer-stats computes, every night, how long each pull request waited for its first review.
It was written years before Patchwork and nobody wants to rewrite it. Patchwork reads its numbers.
## How it runs
1. `scripts/nightly.sh` exports the pull requests
2. `stats/compute.py` computes the waiting times
3. `reports/*.sql` fill the dashboards
* Owner: the platform team

## Check your code with MegaLinter

MegaLinter can check your code on your machine, in seconds and without Docker, each time you commit and push. CI runs the same checks, so you find the errors before it does.

You need [Node.js](https://nodejs.org/) and [uv](https://docs.astral.sh/uv/), plus Git Bash on Windows. To check the prerequisites:

```bash
npx mega-linter-runner@beta --doctor
```

Install the hooks once, from the root of the repository:

```bash
npx mega-linter-runner@beta --install-hooks pre-commit pre-push
```

- On `git commit`, the hook checks the files you commit.
- On `git push`, the hook checks the whole repository.
- The hooks **fix the files they can fix** (formatting, imports...) and **block the commit or the push** when an error is left. Read what changed, add it, and commit again.
- To skip a hook for one command, use `git commit --no-verify` or `git push --no-verify`. CI checks the pull request anyway.
- To remove the hooks: `npx mega-linter-runner@beta --uninstall-hooks`.
- To run the same checks by hand: `npx mega-linter-runner@beta --native`.

Some linters can run code of the repository (their configuration files, `PRE_COMMANDS`). The hooks skip them until you approve the repository with `npx mega-linter-runner@beta --approve-repo`. Read the files that the command lists first, and approve only a repository whose contributors you trust. The linters of this repository need no approval.
