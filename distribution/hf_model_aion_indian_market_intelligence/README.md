---
language:
  - en
license: other
license_name: proprietary-hosted-api-only
tags:
  - finance
  - indian-markets
  - sector-analysis
  - macro-events
  - text-classification
  - event-driven
  - hosted-api
---

# AION Indian Market Intelligence (IMI)

**Hosted Indian financial-event and sector-context API.** The caller supplies one headline, with optional publication time and article body through the REST endpoint. The service returns structured sector and stakeholder interpretation where supported.

This is a **model information card**, not a downloadable inference model. The model weights, private taxonomy and production inference source are proprietary and are not hosted on Hugging Face.

## Intended integration patterns

- Fintech and institutional research: associate returned sector context with your own source-linked event.
- Enterprise policy/compliance triage: attach context to analyst-reviewed workflows, without treating it as legal advice.
- CRM and supply-chain systems: join sector context to customer-owned classifications.
- AI agents / RAG: attach the returned `sector_vector` to the original item in your own retrieval system.

The consumer supplies source collection, licensing, deduplication, storage, workflow, alerts and human review. IMI does **not** fetch RBI or SEBI feeds, parse filings/PDFs, stream live events, place trades or promise forecast accuracy.

## Published API/client contracts

- REST: `POST https://api.aionanalytics.in/v1/analyze`. `headline`, optional `published_at` and `body`. Production API key required.
- Python client **1.0.11**: `headline` and optional `published_at` only; no `body=`. Its default host is legacy, so provide `base_url="https://api.aionanalytics.in"` explicitly.
- Separate MCP wrapper **1.0.6**: `analyze_news(headline, published_at?)`; returns `sector_vector` only.

~~~python
from aion_indian_market_intelligence import AIONClient

client = AIONClient(base_url="https://api.aionanalytics.in")
result = client.analyze("Caller-supplied Indian financial or policy headline")
print(result.get("sector_vector") or {})
~~~

This is a usage example, **not proof of a live authenticated result**. No synthetic sector directions are represented as actual inference.

## Limits and access

Classification confidence is not the probability of a market movement. Sector context is not a recommendation, trading signal, broker integration, market quote or guaranteed forecast. No verified uptime or latency SLA is claimed.

Website demo allowance is separate from production API entitlement. New passkey enrollment was temporarily unavailable as of 10 November 2026; verify current [access terms](https://aionanalytics.in/apis) before registration.

Canonical [integration README](https://github.com/AION-Analytics-India/aion-indian-market-intelligence/blob/main/README.md) · [API specification](https://github.com/AION-Analytics-India/aion-indian-market-intelligence/blob/main/docs/API_SPEC.md) · [website model page](https://aionanalytics.in/models/indian-market-intelligence).
