# Gitflow Workflow Demo

A small Python project demonstrating Gitflow branches, safe conflict resolution,
and GitHub Actions checks on every push.

## Run locally

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
ruff check .
pytest
```

## Branch workflow

- `main` contains production-ready code.
- `develop` is the integration branch for the next release.
- Create `feature/<short-name>` from `develop`; open a pull request back to
  `develop` when it is ready.
- Create `release/<version>` from `develop` for release stabilization. Merge it
  into both `main` and `develop`.
- Create `hotfix/<short-name>` from `main` for urgent production fixes. Merge it
  into both `main` and `develop`.

The CI workflow runs linting and tests for every pushed branch and for pull
requests targeting `main` or `develop`.

## Resolve a merge conflict

Update your feature branch with the latest integration changes before merging:

```powershell
git fetch origin
git switch feature/<short-name>
git merge origin/develop
```

If Git reports conflicts, open each named file and resolve the sections between
`<<<<<<<`, `=======`, and `>>>>>>>`. Keep the intended changes from both sides,
remove the conflict markers, then validate and complete the merge:

```powershell
ruff check .
pytest
git add <resolved-files>
git commit
git push
```

If the conflict is unclear or the changes cannot be combined safely, stop and
coordinate with the other contributors rather than discarding their work.
