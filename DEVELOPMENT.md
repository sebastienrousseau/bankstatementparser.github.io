# Development

## Prerequisites

- `ssg` 0.0.77, pinned in `mise.toml`: `mise install` (or
  `cargo install ssg --locked --version 0.0.77`)
- Python 3.12 or later
- Node.js 24 or later (or 22.22+)
- Locked tooling: `npm ci --ignore-scripts` and
  `python3 -m pip install --require-hashes -r requirements/test.txt`

## Build and test

```sh
make build      # compile static site with ssg and post-build optimization
make test       # run regression tests
make audit      # run WCAG AAA checks and SSG audit
make lint       # verify README, release versions, notes, and SPDX headers
make style      # ruff lint and format check of the Python scripts
make coverage   # pytest suite with its coverage floor
make verify     # run all gates: lint, style, markdown, html, complexity,
                # test, coverage, audit
make serve      # serve compiled site locally from public/
```

`make serve` serves the generated `public/` tree at <http://127.0.0.1:8000/>.

## Commit policy

Create a `feat/vX.Y.Z` branch, increment strictly by `0.0.1`, sign the commit
cryptographically with SSH, and include a DCO sign-off:

```sh
git commit -S -s
```
