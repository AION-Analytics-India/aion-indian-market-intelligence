# Continue and MCP configuration — AION IMI

These are **integration configuration assets**, not a hosted model, independent news feed or native Continue inference service.

- `aion-indian-market-intelligence.yaml`: invokes the installed MCP console entrypoint.
- `aion-indian-market-intelligence-uvx.yaml`: invokes the separately published MCP wrapper using `uvx`.

~~~bash
uvx aion-indian-market-intelligence-mcp
~~~

The published MCP wrapper `1.0.6` accepts `analyze_news(headline, published_at?)` and returns `sector_vector` only. It requires an entitled production `AION_API_KEY` configured through the MCP host's secret-management mechanism. The website demo credential is not an API key; free REST access alone does not establish MCP entitlement.

A consumer builds its own text ingestion, prompt/RAG storage, analyst review and alerts. The wrapper calls the hosted API and does not perform local inference.

Canonical [IMI integration guide](../../README.md) · [API specification](../../docs/API_SPEC.md) · [MCP package source](https://github.com/AION-Analytics-India/aion-mcp-server).

Before submitting to Continue Hub, test both YAML files against the currently released package and validate the current catalogue/access terms. This source update alone is not a Continue Hub publication.
