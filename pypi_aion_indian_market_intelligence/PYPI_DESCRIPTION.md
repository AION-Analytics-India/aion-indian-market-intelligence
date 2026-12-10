# aion-indian-market-intelligence — Python client for hosted IMI

**Published version audited: 1.0.11.** This repository file is a release candidate description; changing it does not update the existing PyPI artifact.

AION Indian Market Intelligence (IMI) interprets **one caller-supplied Indian financial or policy headline** and returns structured sector/context JSON through the hosted AION API. The Python package is an access client. It contains no local inference model, training weights, proprietary taxonomy, news crawler, market quote feed, filing/PDF parser, event queue or broker execution service.

### Published Python interface

~~~python
from aion_indian_market_intelligence import AIONClient

client = AIONClient(base_url="https://api.aionanalytics.in")
result = client.analyze("RBI announces a change in its policy repo rate")
print(result.get("sector_vector") or {})
~~~

Set `AION_API_KEY` in your server environment or pass an eligible key to the client. Published version 1.0.11 accepts `headline` and optional `published_at`, **not** `body=`. To supply optional article body use the documented REST API where entitled. Its bundled default API hostname is legacy; pass the canonical base URL explicitly until an updated version is published.

Use cases include analyst-reviewed fintech research, consumer-operated event enrichment, policy monitoring, sector-aware SaaS/CRM and RAG systems. The consumer provides source collection, verification, customer mapping, retries, storage, notifications and review.

Results are contextual interpretation, not market-return probabilities or investment recommendations. No measured latency or uptime SLA is implied.

The separate `aion-indian-market-intelligence-mcp` package has its own version and license. It exposes `analyze_news(headline, published_at?)` and currently returns `sector_vector` only.

Documentation: https://github.com/AION-Analytics-India/aion-indian-market-intelligence  
API and terms: https://aionanalytics.in/apis  
Complete integration examples: https://github.com/AION-Analytics-India/aion-indian-market-intelligence/blob/main/README.md

**Availability:** current key availability and plans are stated at https://aionanalytics.in/apis.

**Licence:** AION Proprietary Licence from the next release ([LICENSE](https://github.com/AION-Analytics-India/aion-indian-market-intelligence/blob/main/pypi_aion_indian_market_intelligence/LICENSE)). API subscribers in good standing may install and use the client only to access AION's APIs under the Terms of Service. Embedding it in their own products, redistributing it or any other use needs a commercial licence: contact@aionanalytics.in. Versions 1.0.3 to 1.0.8 were released under AGPL-3.0-or-later and keep that licence; 1.0.9 to 1.0.11 were released as proprietary. No model weights are distributed.
