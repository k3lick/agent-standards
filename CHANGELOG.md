# Changelog

All notable changes to agent-standards. Dates and entries are taken from
the git history (`git log`); no releases are invented. There are no git tags
in this repository — `0.1.0` is the version declared in `pyproject.toml`
since the first commit.

## [Unreleased]

### Added — 2026-12-07 (hygiene sweep, branch `hygiene-ariabase-fixes`)

- `.env.example` documenting all nine `AGENT_STANDARDS_*` environment
  variables the code reads, with their real defaults.
- Ruff lint configuration in `pyproject.toml` (conservative baseline:
  pyflakes + pycodestyle errors + import sorting) and a `lint` job in CI.
- Dev extras in `pyproject.toml` (`pip install -e .[dev]` provides pytest
  and ruff); CI now installs test dependencies from them.

### Fixed — 2026-12-07 (hygiene sweep)

- Removed unused imports and sorted import blocks in `cli.py`, `evals.py`
  and four test files (13 ruff findings, no behaviour change).
- Corrected the stale author name `malwar77` to `k3lick` in
  `pyproject.toml` (account renamed 6 Nov 2026).

### Added — 2026-12-04 (`231cdc4`, "Harden backend: env loading,
redaction, status/risk-scan, tests")

- Environment loading from real env vars with optional `.env` fallback
  that never overrides them.
- Redaction of token patterns (Bearer, `sk-`, `ghp_`, `github_pat_`) in
  error output.
- `status` command (JSON profile/standard counts) and `risk-scan`
  (report-only flags for eval/exec/shell=True/pickle/unsafe YAML/TLS-off/
  secrets).
- Test suite grew to 55 tests, all passing.

### Added — 2026-09-16 (`a4721bd`, "ci: enable Dependabot weekly
dependency updates")

- Dependabot weekly dependency updates for pip.

## [0.1.0] — 2026-09-14

Initial release (commits `a0e4b84`, `d1ebb78`, `94e906a`).

- Evidence-backed standards discovery via deterministic AST mining, with
  reference-value tests pinning the discovery math to a fixture codebase.
- BM25-style lexical retrieval with token-budgeted injection (plain
  markdown, Claude Code skill, Cursor rule formats).
- Optional enforcement: standards marked `critical: true` are re-checked
  and a consistency regression fails the build.
- Evals scoring whether changed code follows the standards that were
  injected.
- Dual shell + Python entrypoint: `bin/agent-standards` delegates to the
  Python CLI when available and falls back to a pure-shell path
  (zero dependencies, POSIX, mawk-safe).
- Agent-OS-style agent command prompts (`commands/*.md`) and `install.sh`
  to install them into a project (`.agent-standards/commands/`,
  `.claude/commands/`, `.cursor/rules/`).
- Self-contained HTML dashboard (`export --dashboard`) and live dashboard
  server (`serve`, bound to `127.0.0.1`).
- Local-first: zero API keys; the optional LLM pass is advisory-only and
  expects a local Ollama instance.
