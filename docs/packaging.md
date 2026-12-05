# Notes for distribution maintainers

Bankstatementparser.com is a static documentation website, not a system library
or standalone executable binary. Standard package formats (deb, rpm, Homebrew,
AUR, Nix) and runtime completions therefore do not apply to this repository.

To reproduce the deployable static site locally:

1. Install the Static Site Generator pinned in `mise.toml`: `mise install`
   (or `cargo install ssg --locked --version 0.0.77`)
2. Install Python 3.10 or later.
3. Run `make build`.

The compiled site is placed in `public/`.

Project-authored code and templates are dual-licensed under Apache-2.0 OR MIT.
Verify release tags against `KEYS.asc` and authenticate archives using `SHA256SUMS`.
