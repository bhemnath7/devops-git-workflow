# Screenshot checklist

Save these five screenshots in this folder while on the `feature/screenshots` branch:

| Filename | Capture |
| --- | --- |
| `branches.png` | GitHub branches page showing `main`, `dev`, and retained feature branches |
| `merged-pull-requests.png` | GitHub pull request list showing the merged feature PRs and release PR |
| `commit-graph.png` | GitHub commit history on `main`, showing feature commits and merge commits |
| `ci-passing.png` | GitHub Actions page showing a successful CI run on `main` |
| `v1-release.png` | GitHub release page showing the `v1.0.0` tag and release |

Keep the evidence readable, crop unrelated content, and ensure no credentials or tokens are visible.

## Add the images through pull requests

This repository already has a pushed `feature/screenshots` branch. After saving the image files here:

```powershell
git status --short
git add screenshots\branches.png screenshots\merged-pull-requests.png screenshots\commit-graph.png screenshots\ci-passing.png screenshots\v1-release.png
git commit -m "docs: add workflow screenshots"
git push
```

Open a pull request from `feature/screenshots` into `dev`, wait for CI, and merge it with a merge commit. Then open a release pull request from `dev` into `main`, wait for CI, and merge that with a merge commit.
