# DevOps Git Workflow

A small Flask service built to demonstrate a version-controlled DevOps project and a clear GitHub collaboration workflow.

## Project overview

The service provides a welcome response at `/` and a JSON health check at `/health`. The application is intentionally small so the focus stays on feature branches, pull requests, CI, and release tagging.

## Tools used

- Git and GitHub
- GitHub CLI (`gh`)
- Python 3.12, Flask, and pytest
- Docker
- GitHub Actions

## Project structure

```text
.
├── .github/
│   └── workflows/
│       └── ci.yml
├── app/
│   ├── app.py
│   └── requirements.txt
├── docs/
│   ├── git-workflow.md
│   └── task-log.md
├── screenshots/
│   ├── README.md
│   └── .gitkeep
├── tests/
│   └── test_app.py
├── .dockerignore
├── .gitignore
└── Dockerfile
```

## Run locally

In PowerShell, from the repository root:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r app\requirements.txt
python -m flask --app app.app run --host 127.0.0.1
```

Open `http://127.0.0.1:5000/` for the welcome response or `http://127.0.0.1:5000/health` for the health check. The health endpoint returns `{"status":"ok"}`.

## Run with Docker

Build the image and start the container from the repository root:

```powershell
docker build -t devops-git-workflow .
docker run --rm -p 5000:5000 devops-git-workflow
```

The container listens on port 5000. Stop it with `Ctrl+C`.

## Run tests

Install the pinned dependencies if you have not already, then run:

```powershell
python -m pip install -r app\requirements.txt
python -m pytest -q
```

GitHub Actions runs the same test suite on pushes and pull requests targeting `dev` and `main`.

## Branching strategy

- `main` contains the released version.
- `dev` is the integration branch.
- Each change starts from the latest `dev` on a short-lived `feature/<name>` branch.
- Feature pull requests target `dev`; a release pull request promotes `dev` to `main`.

## Pull request workflow

1. Update local `dev` and create a feature branch from it.
2. Make a focused change using a small, meaningful commit.
3. Run tests locally and push the feature branch.
4. Open a pull request into `dev`, summarize the change, and check CI.
5. Merge with a merge commit after review and passing checks. Keep feature branches for a visible history.
6. Open a release pull request from `dev` to `main`; merge it after checks pass.

See [docs/git-workflow.md](docs/git-workflow.md) for branch, commit, PR, and release details.

## Tags and releases

Releases use annotated semantic-version tags on `main`. For the first release:

```powershell
git switch main
git pull --ff-only origin main
git tag -a v1.0.0 -m "Release v1.0.0"
git push origin v1.0.0
gh release create v1.0.0 --title "v1.0.0" --notes "Initial release of the DevOps Git Workflow project."
```

## Screenshots

Add screenshots of the branch list, merged pull requests, commit history, passing CI run, and the tag/release to `screenshots/`. Use the filenames in [screenshots/README.md](screenshots/README.md) and do not include credentials or unrelated personal information.
