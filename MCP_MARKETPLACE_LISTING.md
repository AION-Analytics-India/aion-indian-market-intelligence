# IMI MCP marketplace listing — canonical draft

**Status:** listing text maintained here; external marketplace publication and registry ownership require independent approval and provider readback.

**Name:** AION Indian Market Intelligence  
**Category:** Finance / Developer tools  
**Tagline:** Caller-supplied Indian financial-event context through the hosted AION API.

**Accurate capability summary:** The published `aion-indian-market-intelligence-mcp` 1.0.6 wrapper exposes the tool `analyze_news(headline, published_at?)`. It calls the hosted AION API using an entitled server-side `AION_API_KEY` and returns **`sector_vector` only**, not a full REST response or a locally executing model. It is useful as a component inside an analyst-reviewed agent, RAG, fintech-research or policy-monitoring workflow.

**Out of scope:** no automatic news feeds, document ingestion, event monitoring, batch endpoint, native alerts, CRM connection, portfolio-risk engine, broker order placement, advice, guaranteed model accuracy or calibrated market-return prediction.

**Example prompts** (user supplies the quoted item):
- "Summarize the sector context of this caller-supplied RBI policy headline."
- "Analyze the likely sector-context differences in this hypothetical SEBI disclosure headline."
- "Attach the returned sector_vector to my own research record for analyst review."

**Access:** This package uses a production API key, **not** a website demo key. Published free REST entitlement does not itself authorize MCP access. Current terms: https://aionanalytics.in/apis. New passkey enrollment was temporarily unavailable as of 10 November 2026.

**Canonical details:** [IMI API specification](docs/API_SPEC.md) · [MCP wrapper source](https://github.com/AION-Analytics-India/aion-mcp-server). License terms belong to the separate MCP package owner; do not alter them in marketplace copy.
