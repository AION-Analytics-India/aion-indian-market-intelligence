# AION Indian Market Intelligence — documentation index

**Canonical documentation repository:** [AION-Analytics-India/aion-indian-market-intelligence](https://github.com/AION-Analytics-India/aion-indian-market-intelligence). This is the only maintained source for IMI public product, integration and distribution documentation. The website, GitLab, Hugging Face, PyPI and marketplace copy are **published derivatives**, not competing sources of truth.

**Evidence/status date:** 10 November 2026. Product and enrollment status can change; confirm current access on the [API catalogue](https://aionanalytics.in/apis).

## Start here

| Reader | Canonical document | Contents |
|---|---|---|
| Business/technical evaluator | [Repository README](../README.md) | Product boundary, four Mermaid diagrams, fintech and cross-industry integration examples, response interpretation and event-driven consumer workflow |
| API implementer | [API specification](API_SPEC.md) | Current REST input/output contract, error and entitlement caveats, Python 1.0.11 and MCP wrapper distinctions |
| Publisher or technical writer | [Canonical vocabulary](CANONICAL_VOCABULARY.yml) | Approved terminology, excluded claims and public disclosure boundaries |
| Publication owner | [Public-surface synchronization](PUBLICATION_STATUS.md) | Platform-by-platform source files, verification status, release gates and readback requirements |
| Python SDK maintainer | [Python package README](../pypi_aion_indian_market_intelligence/README.md) and [package description](../pypi_aion_indian_market_intelligence/PYPI_DESCRIPTION.md) | Public package usage and release-facing copy |
| MCP/agent maintainer | [MCP distribution source](../publish_assets/aion-mcp-server/README.md) | Published wrapper's narrow tool contract; separately managed MCP source repository is linked there |
| Hugging Face maintainer | [Model-card source](../distribution/hf_model_aion_indian_market_intelligence/README.md) and [Space source notes](../hf_space_aion_indian_market_intelligence/README.md) | Accurate hosted-API description; legacy Space code is not the website demo contract |
| Example developer | [Illustrative JSON generator](../distribution/examples/generate_output.py) and [API client notebook](../distribution/examples/sentiment_analysis.ipynb) | Synthetic schema exercises; no unsupported sentiment accuracy or real-time claims |
| Integration host maintainer | [Continue integration](../distribution/continue/README.md) | MCP configuration examples and access boundaries |
| Maintainer | [Changelog](../CHANGELOG.md), [Contributing](../CONTRIBUTING.md) | Document history and contribution scope |

## Public product boundary

- Hosted REST endpoint: `POST https://api.aionanalytics.in/v1/analyze`, for **one caller-supplied** financial/policy headline, optional `published_at` and optional `body`.
- The service returns structured event/sector interpretation. It **does not** supply a live news feed, parse external filings/PDFs, operate your event queue, execute orders or guarantee market outcomes.
- Published Python client `1.0.11` accepts `headline` and `published_at`, **not** `body`. Its legacy default hostname requires an explicit canonical `base_url` in examples until a package release corrects it.
- The separate MCP wrapper `1.0.6` exposes `analyze_news(headline, published_at)` and currently returns `sector_vector` only.
- Web demo allowances and production API entitlements are separate. **As of 10 November 2026, new passkey enrollment is temporarily unavailable**; do not describe new API-key issuance as immediately available. Existing authorized access is not the same as new enrollment.
- Market-quality scores, production latency/availability guarantees, plan-specific response-field enforcement and any optional downstream data-processing claim require additional verification. Do not invent them.

## Documentation maintenance rules

1. Update and review factual statements **here first**. Do not create IMI-specific canonical documents in the intraday/trading repository, website repository or private audit repository.
2. Preserve historical records without treating earlier releases, examples or distribution snapshots as current runtime evidence.
3. Mark synthetic output explicitly. Do not publish unverified sector direction, score, accuracy, latency, privacy retention or data-source rights.
4. Verify the currently *published artifact* for Python, MCP, HF and PyPI, not only unreleased local source.
5. Do not copy sensitive backend implementation, model weights, private taxonomy, source data, secrets, customer information or incident/security details into public files.
6. Once a change is approved, publish audience-adapted derivatives to authorized platform pages. Record exact GitHub source commit and platform-native readback in the [publication matrix](PUBLICATION_STATUS.md).
7. Documentation updates never authorize a production service, passkey, entitlement, billing or API release.
