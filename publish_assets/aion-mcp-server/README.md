# IMI MCP wrapper — distribution copy

**Canonical product documentation:** [IMI integration README](../../README.md) and [API specification](../../docs/API_SPEC.md).  
**Canonical separate MCP code repository:** https://github.com/AION-Analytics-India/aion-mcp-server  
**Published package audited:** `aion-indian-market-intelligence-mcp` 1.0.6. Its owner controls code, licensing and PyPI releases.

The MCP tool `analyze_news(headline, published_at=None)` calls the hosted AION IMI API with a model-entitled `AION_API_KEY`, and returns **`sector_vector` only**. It does not deliver the full REST response, fetch headline feeds, parse financial filings, perform local inference, place orders or run native scheduled alerts.

~~~bash
uvx aion-indian-market-intelligence-mcp
~~~

Use the MCP host's protected environment for `AION_API_KEY`. A website demo key cannot authorize this wrapper. Published free REST entitlement does not automatically include MCP access.

The wrapper is useful as a **component** in an independently implemented agent, LLM/RAG, fintech research, institutional triage or SaaS workflow. The consumer provides source provenance, retrieval, storage, review and output governance. A sector-context value is not a market-return forecast or investment advice.

**License:** The separately published MCP repository declares AGPL-3.0-or-later. This distribution copy does not change that license or the proprietary hosted IMI model/client terms.

This file is maintained in the IMI documentation repository as an *outbound distribution asset*, not a replacement for the MCP package owner's published README. An actual MCP package or marketplace change requires separate source/release authorization and provider readback.

[IMI model](https://aionanalytics.in/models/indian-market-intelligence) · [API catalogue](https://aionanalytics.in/apis)
