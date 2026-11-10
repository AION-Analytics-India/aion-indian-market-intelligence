# IMI public documentation — surface and release matrix

**Canonical owner:** [IMI GitHub repository](https://github.com/AION-Analytics-India/aion-indian-market-intelligence)  
**Evidence cutoff:** 10 November 2026. Update this table after each independent provider readback. This file is release guidance, not evidence that a separate provider has been published.

| Surface | Canonical source in this repository | Last confirmed state / action |
|---|---|---|
| GitHub IMI README | `README.md` | Canonical narrative published in commit `09c47e8`; this repository change further reconciles adjacent documentation |
| GitHub IMI API specification | `docs/API_SPEC.md` | Canonical contract; update before changing public API reference |
| Website IMI model page | `README.md` + `docs/API_SPEC.md` | Nine-page factual corrections were agent-reported live 10 November; expanded integration copy was separately staged; provider readback required for any new promotion |
| Website /for-developers, /for-institutions, /apis | Same | Adapt diagrams and examples; never claim unlaunched leasing or verified SLA |
| Website TXT/PDF API reference | `docs/API_SPEC.md` | Generated/derived; verify same contract, exact links and published PDF/TXT parity |
| GitLab IMI project | `README.md` + `docs/API_SPEC.md` | Project under `aion-analytics-india/intelligence/aion-indian-market-intelligence`; staged reconciliation requires source/target readback before publishing |
| Hugging Face model card | `distribution/hf_model_aion_indian_market_intelligence/README.md` | Correct hosted API, SDK signature and synthetic examples; publish and verify model-repo commit separately |
| Hugging Face Space | `hf_space_aion_indian_market_intelligence/README.md` | Inspect actual remote Space implementation; legacy local Gradio `app.py` differs from website demo terms and contains obsolete host/access URLs; **no automatic publish** |
| PyPI SDK `aion-indian-market-intelligence` | `pypi_aion_indian_market_intelligence/PYPI_DESCRIPTION.md` + `pypi_aion_indian_market_intelligence/README.md` | Published version audited: `1.0.11`; source-doc edits are **not a PyPI release** |
| PyPI MCP `aion-indian-market-intelligence-mcp` | `publish_assets/aion-mcp-server/README.md` | Published version audited: `1.0.6`, narrow `sector_vector` tool; separate package owner and release |
| Continue configs | `distribution/continue/README.md` | Configuration examples only; confirm installed package and API entitlement |
| MCP registry/marketplace | `MCP_MARKETPLACE_LISTING.md` | Staged listing copy; publication and listing ownership require separate authorization |

## Mandatory publication gates

- Re-fetch current destination content/commit before publishing; never overwrite newer changes from other agents.
- Validate REST/SDK/MCP field boundaries and the website-demo/free-API split.
- Reflect the temporary enrollment pause on access pages until the authorized security fix is deployed and verified, without publishing vulnerability details.
- Preserve the current shared site header, origin registration guard, WAF rules and unrelated working-tree edits. Prefer static-only, scoped website release.
- Verify rendered Markdown/diagrams, responsive layout (375/768/1100/1440 px), example syntax, URL targets and provider-native readback.
- For PyPI or marketplace, staging documentation **does not** authorize version bump, upload or publication.
- Maintain a private operational journal for security and release receipts. Do not push private audit findings, internal tokens or operational endpoints into this public repository.

## Release record template

`SURFACE | SOURCE_COMMIT | TARGET_COMMIT_OR_REVISION | FILES | CONTRACT_TESTS | PROVIDER_READBACK | RESULT | ROLLBACK`

Never mark a platform as synchronized until its published content is fetched again and compared with the approved public contract.
