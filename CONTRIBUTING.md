# Contributing

Thank you for contributing to the Bank Statement Parser documentation website.

1. Open an issue for substantial changes.
2. Branch from `main` using `feat/vX.Y.Z`.
3. Add or update tests in `tests/` with every change to `scripts/` or
   `audit/`: a test that fails before the change and passes after it.
   CI runs them on every pull request.
4. Follow `DEVELOPMENT.md`, run `make verify`, and update `CHANGELOG.md`.
5. Commit with SSH signature and DCO trailer: `git commit -S -s`.
6. Open a pull request. Do not merge until all CI checks are green.
