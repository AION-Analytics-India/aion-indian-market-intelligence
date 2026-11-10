# IMI PyPI description — historical distribution pointer

This root-level file is retained for backwards compatibility with earlier release tooling. It is **not** the authoritative package metadata input.

For the Python package's release-facing description use [pypi_aion_indian_market_intelligence/PYPI_DESCRIPTION.md](pypi_aion_indian_market_intelligence/PYPI_DESCRIPTION.md). For the actual published package version, inspect [PyPI](https://pypi.org/project/aion-indian-market-intelligence/) and the built wheel, not an unreleased source file.

Current documented product boundary: a proprietary Python client for a hosted **caller-supplied headline** REST API. No bundled news feed, local model inference, automatic document parsing, broker execution or guaranteed outcome.

**Published SDK 1.0.11:** `headline` and optional `published_at`, no `body=`. Explicit canonical base URL may be required due to the legacy default host. The separate MCP package is independently versioned and returns `sector_vector` only.

Documentation publication does not change PyPI metadata. A package release needs separate authorization and artifact readback.
