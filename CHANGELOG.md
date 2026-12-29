# Changelog

All notable changes to this website are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Changed

- The Cloudflare Workers say what they are: `bankstatementparser` is now `bankstatementparser-site` and
  `bankstatementparser-preview` is now `bankstatementparser-site-preview`. The route and the site are
  unchanged.
- Release tags signed on the CachyOS workstation verify: `KEYS.asc`,
  `KEYS.md` and `.github/allowed_signers` list its key
  (`SHA256:6ikFVl77+EMgfPWWJIlHX5RFh3JMONgPABu/dT6nir8`), and every
  key names the GitHub noreply address instead of a personal one.
- `CONTRIBUTING.md` states the test policy the site already follows:
  every change to `scripts/` or `audit/` comes with a test in `tests/`
  that fails before it and passes after it.
- Hosting: bankstatementparser.com is served from Cloudflare Workers
  static assets instead of GitHub Pages (`wrangler.jsonc`,
  `deploy-cloudflare.yml`, which replaces the Pages job in `ci.yml`).
  `worker/index.js` sends www to the apex with a 301 and answers a
  missing path with the 404 page and a 404 status.
- Moved pages (`/faq/`, `/contribute/`) answer a 301 from
  `docs/_redirects` instead of a meta-refresh page.
- `docs/` no longer carries the Pages-only `CNAME`, `.nojekyll` and
  `404.html`, ssg's build caches, or ssg's `_headers`, whose
  same-origin CSP would block what each page's own CSP allows;
  `docs/.assetsignore` keeps the ADRs, release notes and other
  repository documents in `docs/` off the site. `public/` is no longer
  committed.
- ssg 0.0.77 is pinned in `mise.toml`; `scripts/check_ssg_pin.py` (in
  CI) fails when the pin is not the latest release, `release.yml`
  installs another version, or `docs/` was built by another version.
- `release.yml` installs ssg from its checksummed release archive
  instead of a cached `cargo install` (zizmor cache-poisoning), and
  the release and DCO checkouts keep no credentials.
- CI: axe-core runs over every page in the quality gate.
- Dependencies: hypothesis 6.170.18 (#59), then 6.170.28 (#64),
  html-validate 11.23.0 (#60), then 11.25.0 (#65), actions/setup-node
  7.2.0 (#63); `@lhci/cli` uses chrome-launcher 1.2.3, which drops the
  rimraf/glob 7 chain (GHSA-c6wh-w8c3-cv3g).

### Fixed

- Accessibility (axe-core, 14 violations to 0): terminal boxes that
  scroll can now be reached by keyboard, and pages with two or more
  scrollable tables name each after the heading above it instead of
  repeating one label.

## [0.0.37] - 2026-11-28

### Changed

- CI: four pinned actions move to their latest releases:
  codeql-action 4.39.5, markdownlint-cli2-action 25.1.0,
  cosign-installer 4.1.4 and sbom-action 0.24.4.
- Listed 0.0.37 as the supported version in `SECURITY.md` and
  `.github/SECURITY.md`.

### Fixed

- `codeql.yml` labelled its v4 CodeQL pin `# v3`; the comment now
  names the release, v4.39.5.

## [0.0.36] - 2026-11-27

### Added

- Signed releases: the release workflow signs the archive, the SBOM
  and `SHA256SUMS` with keyless cosign (`.sig` and `.pem` per file),
  attaches SLSA Build Level 3 provenance from slsa-github-generator's
  generic generator (`bankstatementparser-site-v<version>.intoto.jsonl`),
  and publishes in a last job so the notes cover every asset.
- Atheris fuzzing of `scripts/validate-frontmatter.py`
  (`fuzz/fuzz_frontmatter.py`, locked in `requirements/fuzz.txt`), run
  for two minutes by a new CI job.
- A Docs Lint workflow: the README template gate
  (`scripts/validate_readme.py`) and markdownlint with the suite's
  `.markdownlint-cli2.jsonc`.
- CI runs `ruff check`, `ruff format --check`, `make lint`, `npm audit`,
  `pip-audit` on every locked requirements file, and pytest with a
  coverage floor of 20% (measured 20.9%). `make verify` runs the same
  gates.
- `package.json` and `package-lock.json` lock the Node tooling
  (`html-validate` 11.21.1, `markdownlint-cli2` 0.24.2, `@lhci/cli`
  0.16.1); Dependabot watches npm too.
- The suite's issue forms, pull request template and Contributor
  Covenant `CODE_OF_CONDUCT.md`.

### Changed

- Built the site with `ssg` 0.0.77, the latest release.
- `LICENSE` carries the Apache-2.0 text (as `LICENSE-APACHE` does), so
  licence scanners recognise it; the site stays Apache-2.0 OR MIT.
- Formatted the Python with ruff (`ruff.toml`) and adopted the suite's
  Scorecard workflow.
- Moved `html-validate` from 10 to 11.21.1, clearing the glob and
  minimatch advisories, and held markdownlint's `katex` at 0.19.1 with
  an npm override (GHSA-238p-pmpm-9mq7).
- Listed 0.0.36 as the supported version in `SECURITY.md` and
  `.github/SECURITY.md`.

### Fixed

- Listed `SHA256SUMS` itself in the release notes' Checksums section:
  the release attaches it, but only its contents were listed.
- Corrected the README's Node floor from 20+ to 22.22+ or 24.8+, what
  the locked tools require.
- Fixed the Markdown lint findings: blank lines around the changelog
  page's headings and lists, and bare URLs and email addresses.

### Removed

- `tests/property.test.js`, which tested inline copies of string
  handling rather than the site, with `fast-check` never installed.

## [0.0.35] - 2026-11-26

### Added

- `scripts/check_complexity.py`, the suite's standard-library
  complexity gate, copied unchanged from core. It holds every Python
  function under cyclomatic 10, cognitive 15, Halstead difficulty 30
  and 60 lines (500 lines per file); no function is over a ceiling, so
  `scripts/complexity_baseline.json` is empty and must stay so. CI and
  `make verify` run it.

### Changed

- Moved the version from 0.0.10 to 0.0.35 so the website joins the
  bankstatementparser suite's lockstep release: core, its thirteen
  satellite packages and bankstatementparser.com now share one
  version. The maintainer authorised the jump. 0.0.10 was merged to
  `main` but never tagged, so its changes ship in this release.
- Built the site with `ssg` 0.0.76 locally, in the release workflow
  and in the devcontainer.
- Bumped the test requirements (the python-test group in #46, then
  `hypothesis` 6.170.15 in #48 and 6.170.17 in #51) and the GitHub
  Actions group: `github/codeql-action` 4.39.3 in #49, then 4.39.4 and
  `ossf/scorecard-action` 2.6.0 in #52.
- Listed 0.0.35 as the supported version in `SECURITY.md` and
  `.github/SECURITY.md`, which still named 0.0.2.
- Ignored `.lighthouseci/`, the Lighthouse CI report directory.

### Fixed

- Gave the 404 and thanks page buttons their own text colour again:
  the content link rule painted them in the accent on the button
  background (1.14:1 in dark mode).
- Made the active FAQ filter pill readable in system dark mode
  (1.56:1 before, 12.29:1 now), replaced the pills' `role="tablist"`
  with `role="group"` and `aria-pressed`, and cropped the About page
  avatar instead of squashing it, restoring Lighthouse 100 on those
  pages.
- Brought first paint under the 1000 ms Lighthouse budget (simulated
  mobile throttling) on every page, from about 1200 ms to about
  900 ms: `scripts/asset_bundle.py` merges the four render-blocking
  stylesheets ssg links into one fingerprinted file with its own SRI
  hash, and defers the search script.
- Made the "WCAG 2.2 AAA & Lighthouse Quality Gate" check run
  Lighthouse CI: it installed `pa11y-ci` and `@lhci/cli` but ran
  neither. It now runs `make lighthouse` (`@lhci/cli` 0.16.1) over every
  page of `docs/` with `.lighthouserc.cjs`, which replaces
  `.lighthouserc.json`, skips the redirect stubs and checks the noindex
  404 and offline pages' SEO audit by audit.

## [0.0.9] - 2026-11-01

### Fixed

- Linked every page by its canonical URL (`/formats/`, not
  `/formats/index.html`) in `_layouts/header.html`, `_layouts/footer.html`
  and `_posts/`, so internal links no longer point at duplicates of
  canonical pages.
- Made `scripts/post-build.py` list only indexable pages in `sitemap.xml`:
  a page that is `noindex`, a redirect, or not its own canonical is left
  out.
- Redirected the moved pages `/faq/` and `/contribute/` to `/faqs/` and
  `/contributing/` with meta-refresh pages generated from
  `config/redirects.json`, and published the 404 page at `/404.html`,
  the path GitHub Pages serves for a missing URL.
- Titled releases `bankstatementparser.com <version>` and introduced the
  checksum block in `scripts/release_notes.py`, per the release format.

### Changed

- Built the site with `ssg` 0.0.72 locally, in the release workflow and in
  the devcontainer.
- Split `scripts/regression-test.py` and `scripts/validate_readme.py` into
  small checks, and added `tests/test_complexity.py` so CI holds every
  Python function to the complexity ceilings.

## [0.0.8] - 2026-10-31

### Fixed

- Preserved `docs/_csp/` assets and emitted `.nojekyll` during GitHub Pages
  staging in `.github/workflows/ci.yml` and `scripts/post-build.py` so the
  extracted search widget stylesheet and script no longer return HTTP 404 in
  production.
- Embedded `#ssg-search-btn` and `#ssg-search-overlay` rules directly in
  `styles.css` and `_layouts/styles.css` to prevent unstyled SVG search icons
  and modal overlays from appearing in the page flow.
- Updated `.footer-grid` in `styles.css` and `_layouts/styles.css` from 3
  columns to 4 columns (`1.4fr 1fr 1fr 1fr`) to match the 4-column footer
  layout in `_layouts/footer.html`.

## [0.0.7] - 2026-10-30

### Fixed

- Resolved CodeQL code scanning alerts 41 and 42 (`py/empty-except`) in
  `scripts/post-build.py` by using `Path.unlink(missing_ok=True)` for optional
  news sitemap cleanup and failing fast on malformed `manifest.json` payloads.
- Removed broad `try ... except Exception` suppression in
  `scripts/validate_spdx_headers.py`.

## [0.0.6] - 2026-10-30

### Added

- Generated `llms-full.txt` alongside `llms.txt` in `scripts/post-build.py` to
  provide single-request full documentation context for AI coding agents.
- Added property-based and unit tests in `tests/test_frontmatter.py` covering
  `SOURCE_DATE_EPOCH` resolution, URL classification, and script-safe entity
  encoding.

### Changed

- `KEYS.asc` and `.github/allowed_signers` trust a second maintainer signing
  key, `SHA256:kIOPAavp1TCEauTr1tTIN3cv+tSs6F9m/4lZjuM9tqk` (rousseau-mbp-m1),
  so release tags can be signed on either maintainer machine.
- Upgraded CI workflows to Node.js 24 (npm 11) and `ssg` 0.0.69, and bumped
  GitHub Actions and `hypothesis` (`6.170.8`) dependencies (#38, #39, #41, #42).
- Refactored `scripts/post-build.py` and `_layouts/main.js` into modular
  functions adhering strictly to complexity ceilings, removing 40 unused legacy
  template files.

### Fixed

- `KEYS.asc` is now in OpenSSH allowed-signers format, so
  `git -c gpg.ssh.allowedSignersFile=KEYS.asc tag -v <tag>` verifies release
  tags. It previously held a bare public-key line that Git rejected as
  "invalid key". `KEYS.md` documents the command and lists each key's
  fingerprint.
- `scripts/post-build.py` now honours `SOURCE_DATE_EPOCH` when emitting
  `<lastmod>` in `sitemap.xml`, ensuring reproducible builds across arbitrary
  dates.
- Fixed unquoted dictionary keys in `scripts/release_notes.py`
  (`first_release_changes`) and hardened template Content Security Policy
  headers by removing `'unsafe-inline'`.

## [0.0.5] - 2026-10-11

### Changed

- Upgraded SSG compiler pin in release automation to v0.0.67.
- Standardized release workflow build and audit sequencing to ensure byte-for-byte
  reproducible release archives.

### Fixed

- Resolved CodeQL code scanning alert 39 (py/bad-tag-filter) in
  `scripts/post-build.py` by permitting whitespace and attributes in closing
  script tags.

## [0.0.4] - 2026-10-11

### Added

- Injected Schema.org `BreadcrumbList` structured data across all subpages to
  enable hierarchical rich snippets in Google search results.

### Changed

- Standardized `sitemap.xml` generation to strictly emit canonical directory
  permalinks without `index.html` suffixes, eliminating Google Search Console
  redirect and alternate page warnings.
- Unified OpenGraph (`og:url`), international hreflang (`hreflang="en"`), and
  canonical URLs across all layouts and markdown frontmatter to trailing slashes.
- Upgraded `robots.txt` distribution across `public/` and `docs/` build targets.

### Fixed

- Eliminated soft-404 indexing errors in Google Search Console by tagging `404/`
  and `offline/` with `<meta name="robots" content="noindex, follow">`,
  excluding them from `sitemap.xml`, and disallowing them in `robots.txt`.

## [0.0.3] - 2026-10-10

### Added

- Documented complete support across all 8 structured banking formats:
  CAMT (052/053/054), PAIN.001, MT940, MT942, OFX/QFX, BAI2, CSV, and PDF.
- Documented Apache Parquet streaming (`ParquetStreamWriter`) and batch export
  alongside plain-text ledger accounting models (hledger, beancount, ledger-cli).
- Generative Engine Optimization (GEO) architecture with direct-answer BLUF
  headers, structured entity graphs, and voice-search FAQ cards.
- Documented two-way bank reconciliation (`reconcile_payments_and_statements`),
  treasury analytics (`analyze_statement_transactions`), and PDF forensics.

### Changed

- Upgraded compilation and audit pipeline to the latest local SSG generator.
- The footer reads "© 2026 Sebastien Rousseau. Bank Statement Parser.",
  with the name linked to <https://sebastienrousseau.com/> (`rel="author"`),
  across all layouts.

### Fixed

- Merges to `main` reach the live site again. The Pages source is "GitHub
  Actions", but no workflow deployed, so nothing merged since 28 July 2026
  was published. CI now deploys the validated `docs/` tree after its checks
  pass on `main`, leaving out ssg's build caches.
- `scripts/validate-frontmatter.py` checks only the frontmatter block. It
  searched the whole file, so a page missing `title:` passed when its body
  mentioned "title:".
- `/.well-known/security.txt` and `/security.txt` are published. The
  build left an empty `security.txt` and no `.well-known` copy, and the
  source's `Canonical:` named the old github.io address. The build now
  writes both paths from the one source, and the regression test fails if
  either is missing a required field.
- The Pages artifact includes `.well-known/`. The upload action drops
  dot-folders by default, so `/.well-known/security.txt` stayed 404 after
  the first deploy; the deploy now fails if it is missing.

### Security

- CodeQL also scans the GitHub Actions workflows, and ignores the
  generated `public/` and `docs/` trees.
- Dependabot also keeps the Python test dependencies current.
- Every GitHub Action is pinned by commit SHA.
- Property-based (Hypothesis) tests fuzz the frontmatter validator in CI.

## [0.0.2] - 2026-09-27

### Added

- Repository Gold Standard compliance: added `DEVELOPMENT.md`, `CODE_OF_CONDUCT.md`,
  `CONTRIBUTING.md`, `GOVERNANCE.md`, `SUPPORT.md`, `CITATION.cff`, `KEYS.asc`,
  `KEYS.md`, `DCO.txt`, and `.compliance.yml`.
- Established `docs/` root documentation containing `docs/ARCHITECTURE.md`,
  `docs/packaging.md`, `docs/adr/`, and release highlights in `docs/releases/`.
- Rebuilt `README.md` in strict adherence to `/Users/seb/Code/README-TEMPLATE.md`
  and gated layout conformance with `scripts/validate_readme.py`.
- Automated release workflow (`.github/workflows/release.yml`) with reproducible
  archive packaging (`scripts/release_backfill.py`), CycloneDX SBOM generation,
  and formatted GitHub release composition (`scripts/release_notes.py`).
- Added OpenSSF Scorecard and DCO verification workflows in `.github/workflows/`.
- Developer tooling configuration: `.editorconfig` and `.pre-commit-config.yaml`.

### Changed

- Updated static output directory to `public/` and upgraded SSG compilation to 0.0.63.

## [0.0.1] - 2026-09-01

### Added

- Migrated bankstatementparser.com to native Rust Static Site Generator (ssg)
  compilation with Skeletonic CSS and Apple HIG navigation (#4).
- WCAG 2.1 AAA accessibility contrast tokens and full keyboard navigation.
- Subresource Integrity (SRI) and Content Security Policy (CSP) security headers.
- Self-hosted asset delivery and zero third-party telemetry (#1).
- Dual licensing under Apache-2.0 OR MIT (#2, #3).

[Unreleased]: https://github.com/sebastienrousseau/bankstatementparser.github.io/compare/v0.0.35...HEAD
[0.0.35]: https://github.com/sebastienrousseau/bankstatementparser.github.io/compare/v0.0.9...v0.0.35
[0.0.9]: https://github.com/sebastienrousseau/bankstatementparser.github.io/compare/v0.0.8...v0.0.9
[0.0.8]: https://github.com/sebastienrousseau/bankstatementparser.github.io/compare/v0.0.7...v0.0.8
[0.0.7]: https://github.com/sebastienrousseau/bankstatementparser.github.io/compare/v0.0.6...v0.0.7
[0.0.6]: https://github.com/sebastienrousseau/bankstatementparser.github.io/compare/v0.0.5...v0.0.6
[0.0.5]: https://github.com/sebastienrousseau/bankstatementparser.github.io/compare/v0.0.4...v0.0.5
[0.0.4]: https://github.com/sebastienrousseau/bankstatementparser.github.io/compare/v0.0.3...v0.0.4
[0.0.3]: https://github.com/sebastienrousseau/bankstatementparser.github.io/compare/v0.0.2...v0.0.3
[0.0.2]: https://github.com/sebastienrousseau/bankstatementparser.github.io/compare/v0.0.1...v0.0.2
[0.0.1]: https://github.com/sebastienrousseau/bankstatementparser.github.io/releases/tag/v0.0.1
