# Contributing

1. Start from an up-to-date `develop` branch:

   ```powershell
   git switch develop
   git pull --ff-only origin develop
   git switch -c feature/<short-name>
   ```

2. Make a focused change and add or update tests.
3. Before pushing, run `ruff check .` and `pytest`.
4. Push the feature branch and open a pull request into `develop`. Include a
   clear summary, test results, and any conflict-resolution notes.
5. Keep `main` production-ready. Release and hotfix branches follow the process
   described in the README.

When a merge conflict occurs, merge the latest target branch into your feature
branch and resolve it there. Preserve valid changes from both branches, remove
all conflict markers, and rerun linting and tests before pushing.
