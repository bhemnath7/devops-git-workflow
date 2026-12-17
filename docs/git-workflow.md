# Git workflow

This project uses a lightweight GitHub flow to keep changes reviewable and releases traceable.

## Branching strategy

- `main` is the release branch. Changes reach it through a release pull request from `dev`.
- `dev` is the shared integration branch.
- Create each `feature/<name>` from the latest `dev`. Feature branches are pushed to GitHub and retained after merge so the workflow remains visible.
- Do not commit directly to `dev` or `main` after the initial repository commit.

Typical feature setup:

```powershell
git switch dev
git pull --ff-only origin dev
git switch -c feature/<name>
git push -u origin feature/<name>
```

## Commit style

Use small commits with a short imperative description and one of these prefixes:

- `feat:` for application or project features
- `fix:` for bug fixes
- `docs:` for documentation
- `ci:` for automation and CI configuration
- `chore:` for maintenance and repository setup

Examples: `feat: add Flask app and route tests`, `ci: add GitHub Actions test pipeline`.

## Pull request process

1. Make one coherent change on a feature branch and run the relevant tests locally.
2. Push the branch and open a pull request into `dev` with a clear title and a short summary, including validation results.
3. Wait for required CI checks and address failures before merging.
4. Merge with a merge commit; do not squash or delete the feature branch.
5. When `dev` is ready to release, open a pull request from `dev` to `main`. Review the changes and passing checks, then merge with a merge commit.

## Tags and releases

Create a version tag only after the release pull request has been merged and local `main` is up to date. Use an annotated tag so the release point has a message:

```powershell
git switch main
git pull --ff-only origin main
git tag -a v1.0.0 -m "Release v1.0.0"
git push origin v1.0.0
gh release create v1.0.0 --title "v1.0.0" --notes "Initial release of the DevOps Git Workflow project."
```

For later releases, increment the semantic version as appropriate and update the release notes.
