# Changelog

## [Access wording correction] - 2026-12-09

- Corrects the 8 December entry below, which is kept as written. Since 8 December 2026 (evening) AION sign-up uses no passkeys: a free API key and a website demo key need a verified email (a one-time code sent to the address) and a consented device check (one free key per device). Self-service free API keys are available again; requesting developer access by email remains another route.
- README, `docs/API_SPEC.md` and the Hugging Face Space README no longer say a passkey is required or that self-service keys are paused. Dated history (10 November) is kept. Numbers are still not typed here.
- Checked against the live API catalogue, demo key page and IMI model page on 9 December 2026.
- **Documentation-only change.** No API runtime, billing, website, PyPI package or MCP registry was changed by this commit.

## [Access wording] - 2026-12-08

- README and `docs/API_SPEC.md`: new developer access is by request while self-service API keys are paused for new sign-ups; existing keys keep working.
- The website demo passkey is required, not optional (a demo key is refused without one since 4 December 2026). The earlier text called it optional.
- Plan and demo numbers are no longer typed here; the API catalogue and the demo key page state them from AION's billing catalogue, so this repository cannot drift from them.
- **Documentation-only change.** No API runtime, billing, website, PyPI package or MCP registry was changed by this commit.

## [Public documentation reconciliation] — 2026-11-10

- Established `docs/INDEX.md` and `docs/PUBLICATION_STATUS.md` as the canonical IMI documentation map and cross-platform release ledger.
- Reconciled API, SDK, MCP, Hugging Face, Continue, PyPI-description and marketplace *source documents* with the published interface versions and the integration diagrams introduced in README commit `09c47e8`.
- Clarified caller-supplied input, consumer-built event-driven workflows, optional fields, synthetic examples, the legacy Python 1.0.11 host/default, MCP 1.0.6's sector-vector-only output and the separate website-demo allowance.
- Replaced obsolete sentiment notebook and generator claims with explicitly synthetic IMI client/schema examples; corrected the Continue uvx package selector.
- Recorded temporary new-passkey-enrollment unavailability and unresolved plan-specific field gates; did not claim a production security fix, validated model accuracy or leasing availability.
- **Documentation-only GitHub change.** No API runtime, billing, database, model, website deployment, Hugging Face/GitLab publication, PyPI package or MCP registry was changed by this commit.

## [Marketplace Release] — 2026-06-06

### Changed

- Published `aion-indian-market-intelligence` 1.0.6 to PyPI with MCP registry ownership marker.
- Updated Continue/MCP distribution manifests to 1.0.6.
- Published official MCP registry entry `io.github.AION-Analytics/aion-indian-market-intelligence` and deprecated the legacy `aion-news-to-signal` entry.

## [Public Repo Hardening] — 2026-06-05

### Changed

- Public repository scope hardened to user documentation, demo wrappers, public package clients, and public package sources only.
- Local inference runtime, private taxonomy files, backend API code, review queues, release feeds, automation scripts, and internal agent governance files removed from public tracking.
- Public directory names normalized around `aion-indian-market-intelligence`.
- `aion-newsimpact` moved under `packages/`.
- Hugging Face Space directory renamed to `hf_space_aion_indian_market_intelligence/`.
- Hugging Face model-card distribution directory renamed to `distribution/hf_model_aion_indian_market_intelligence/`.
- PyPI package workspace renamed to `pypi_aion_indian_market_intelligence/`.
- Public copy aligned around "AION Indian Market Intelligence", "macro event intelligence", and "sector impact analysis".

### Security

- `.gitignore` expanded to keep private runtime, taxonomy, calibration, training, backend, review, calendar-source, archive, and agent-governance files local-only.
- Public docs now state that production weights, coefficients, private taxonomy files, and backend runtime logic are not distributed.

## [Rename] — 2026-06-04

### Changed

- GitHub repository identity moved to `aion-indian-market-intelligence`.
- PyPI public package identity moved to `aion-indian-market-intelligence`.
- MCP entrypoint `aion-indian-market-intelligence-mcp` established as the canonical public entrypoint.

## [Initial Public Contract]

### Added

- Managed API client for AION Indian Market Intelligence.
- MCP-compatible wrapper for agent and IDE workflows.
- Public output contract centered on `sector_vector`.
