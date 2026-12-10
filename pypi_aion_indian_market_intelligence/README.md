# aion-indian-market-intelligence

[![PyPI](https://img.shields.io/pypi/v/aion-indian-market-intelligence)](https://pypi.org/project/aion-indian-market-intelligence/)  
**Licence:** AION Proprietary Licence from the next release ([LICENSE](https://github.com/AION-Analytics-India/aion-indian-market-intelligence/blob/main/pypi_aion_indian_market_intelligence/LICENSE)). API subscribers in good standing may install and use the client only to access AION's APIs under the Terms of Service. Embedding it in their own products, redistributing it or any other use needs a commercial licence: contact@aionanalytics.in. Versions 1.0.3 to 1.0.8 were released under AGPL-3.0-or-later and keep that licence; 1.0.9 to 1.0.11 were released as proprietary. No model weights are distributed.

AION Indian Market Intelligence is a hosted API for structured Indian sector and stakeholder context from **caller-supplied** financial and policy headlines. This Python package sends requests to the service. It does not provide local inference, automatic feed ingestion, market quotes, alerts, PDF extraction or trade execution.

## Installation and supported published call

~~~bash
python -m pip install aion-indian-market-intelligence
~~~

~~~python
from aion_indian_market_intelligence import AIONClient

client = AIONClient(base_url="https://api.aionanalytics.in")
result = client.analyze(
    "RBI announces a change in the policy repo rate",
    published_at="2026-06-05T09:00:00+05:30",
)
print(result.get("sector_vector") or {})
~~~

**Required:** An entitled `AION_API_KEY` in the server environment or passed explicitly. Published version **1.0.11** supports `headline` and optional `published_at`, but **not** `body=`. The version's default host is legacy; use the explicit canonical host shown above. The REST endpoint may accept an optional article body; see [API specification](../docs/API_SPEC.md).

## Output and uncertainty

The canonical public context field is `sector_vector`. Other response fields may be present according to the deployed API contract; for example `confidence`, `vix_regime`, `stakeholder_views` or sector summaries. Do not rely on undocumented fields or assume all plans return identical entitled fields. Signed scores are contextual, not forecasts of stock returns, buy/sell instructions or calibrated probabilities.

~~~json
{
  "headline": "Synthetic demonstration only",
  "sector_vector": {"fictional_sector_a": 0.2, "fictional_sector_b": -0.1},
  "confidence": 0.65
}
~~~

**The above response is synthetic schema illustration, not a captured model result or real sector taxonomy.**

## API versus MCP

The separately published `aion-indian-market-intelligence-mcp` **1.0.6** invokes hosted analysis through `analyze_news(headline, published_at?)` and returns the `sector_vector` only. An MCP entitlement is not automatically available on the free REST plan; check the [current catalogue](https://aionanalytics.in/apis). The browser demo uses separate credentials and allowance.

## Integrations

A consumer may enrich an authorized event stream, portfolio research item, RAG index or internal sector exposure mapping by calling IMI once per headline. The consumer must supply event sourcing, deduplication, storage, retries and human review. No native IMI streaming transport or response-time guarantee is implied.

See the canonical [README integration guide](../README.md), its four diagrams, [documentation index](../docs/INDEX.md) and [API specification](../docs/API_SPEC.md).

**Access:** installing the package does not issue an API key. Current key availability and plans: https://aionanalytics.in/apis.
