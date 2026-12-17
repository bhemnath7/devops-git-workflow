# Task log

Commands below were run from the project root in PowerShell. Results are recorded from the checked command output.

| Step | Commands used | Result |
| --- | --- | --- |
| Verify tools and working folder | `git --version`; `git config user.name`; `git config user.email`; `gh --version`; `gh auth status`; `Get-ChildItem -Force`; `git rev-parse --is-inside-work-tree` | Git and `gh` were available, configured, and authenticated as `bhemnath7`. The target folder was empty and not already a repository. |
| Initialize the repository | `git init -b main`; `git add README.md .gitignore`; `git commit -m "chore: initialize project documentation and ignore rules"` | Created `main` and the initial commit `dd24c3a`. |
| Create the public GitHub repository | `gh repo create devops-git-workflow --public --source . --remote origin --push` | Created `https://github.com/bhemnath7/devops-git-workflow` as a public repository and pushed `main`. |
| Create the integration branch | `git switch -c dev`; `git push -u origin dev` | Created and published `dev` from the initial `main` commit. |
| Add the Flask app and tests | `git switch -c feature/flask-app`; `git push -u origin feature/flask-app`; `python -m pytest -q`; `git commit -m "feat: add Flask app and route tests"`; `git push`; `gh pr create --base dev --head feature/flask-app ...` | Both tests passed. PR #1 was merged into `dev` with a merge commit; the feature branch was retained. |
| Add Docker support | `git switch -c feature/docker`; `git push -u origin feature/docker`; `docker build -t devops-git-workflow:local .`; `docker run --detach --rm --name devops-git-workflow-check --publish 127.0.0.1:5001:5000 devops-git-workflow:local`; `docker stop devops-git-workflow-check`; `docker image rm devops-git-workflow:local`; `git commit -m "feat: add Docker container configuration"`; `git push`; `gh pr create --base dev --head feature/docker ...` | Image built successfully; `/` and `/health` returned expected responses. PR #2 was merged into `dev` with a merge commit; the feature branch was retained. |
| Add CI | `git switch -c feature/ci-pipeline`; `git push -u origin feature/ci-pipeline`; `python -m pytest -q`; `git commit -m "ci: add GitHub Actions test pipeline"`; `git push`; `gh pr create --base dev --head feature/ci-pipeline ...` | Local tests passed. PR #3 was merged into `dev`; the push-triggered CI run succeeded, including dependency installation and pytest. |
| Write project documentation | `git switch -c feature/documentation`; `git push -u origin feature/documentation` | Prepared the README, workflow guide, and this task log on the documentation feature branch. |
