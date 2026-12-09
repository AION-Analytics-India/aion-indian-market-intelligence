# IMI — published integration and API contract

**Status:** public documentation reconciled 10 November 2026. This describes published interfaces and known limits, **not** confirmation of a successful authenticated production request. Source of truth: [IMI README](../README.md). [Documentation index](INDEX.md).

## Product boundary

AION Indian Market Intelligence is a hosted interpretation service for **one caller-supplied** Indian financial or policy headline. Optional REST inputs can supply publication time and article body. The endpoint does not fetch RBI/SEBI/NSE/BSE publications, crawl news, verify external sources, parse PDFs/filings, provide a feed or push notifications. Applications implementing any of those functions do so independently.

### REST API

~~~http
POST https://api.aionanalytics.in/v1/analyze
X-API-Key: YOUR_SERVER_SIDE_API_KEY
Content-Type: application/json
~~~

Request example:

~~~json
{
  "headline": "RBI announces a change in the policy repo rate",
  "published_at": "2026-06-05T09:00:00+05:30",
  "body": "Optional article context supplied by your application."
}
~~~

| Request field | Published REST contract | Notes |
|---|---|---|
| `headline` | Required string | Do not send a feed or multiple unrelated events |
| `published_at` | Optional string | ISO-8601 datetime is shown in examples; the deployed input validation/accepted boundary formats have not been fully established |
| `body` | Optional string | REST only in published interfaces; Python 1.0.11 and MCP 1.0.6 do not accept it |

No public maximum headline/body length is claimed because the request-boundary changes are not deployed and validated. Undocumented internal routing/override fields are **not** supported public inputs.

### Response handling

| Public field | Interpretation | Required consumer behavior |
|---|---|---|
| `headline` | Caller-supplied headline echoed in response | Associate it with your own source ID |
| `confidence` | Classification confidence, **not** probability of future price movement | Never treat as calibrated market-outcome certainty |
| `sector_vector` | Canonical signed sector-context mapping; documented configuration has 32 sectors | Preserve signs; handle absent/partial data explicitly |
| `top_positive_sectors` / `top_negative_sectors` | Optional compact sector summaries | Do not equate with trade instructions |
| `stakeholder_views` | Optional structured stakeholder interpretation | Keep qualifications, route to human review |
| `macro_signal` / `vix_regime` | Context when available | Handle null/missing values |
| `cultural_context` | Conditional context indicator/explanation | Handle unsupported/missing cases |

**Field entitlement warning:** the audited public scrubber exposes a shared projection; the exact promised fields per Free/Builder/Professional plan remain a product-owner decision. Do not claim server-enforced field gating until approved and verified. Ignore additional unrecognized response keys, and never rely on internal identifier or execution fields.

A synthetic schema illustration is available in the [README](../README.md#how-to-interpret-and-consume-the-response). Example sector values there are explicitly fictional, **not a live IMI prediction**.

## Python client — published version 1.0.11

~~~bash
pip install aion-indian-market-intelligence
~~~

~~~python
from aion_indian_market_intelligence import AIONClient

client = AIONClient(base_url="https://api.aionanalytics.in")
result = client.analyze("RBI announces a change in the policy repo rate")
print(result.get("sector_vector") or {})
~~~

The published `analyze()` accepts `headline` plus optional `published_at`. It **does not** accept `body=`. An authenticated, entitled `AION_API_KEY` is required. Version 1.0.11 still has a legacy API hostname as its default; explicitly pass the canonical base URL until a compatible published version corrects this.

## Separate MCP wrapper — published version 1.0.6

~~~bash
uvx aion-indian-market-intelligence-mcp
~~~

Tool contract:

~~~text
analyze_news(headline: str, published_at: str | None = None)
~~~

Returns `sector_vector` only. Does not return all REST fields, fetch feeds, run local inference or execute trades. Configure the API key in the MCP host's secret mechanism.

## Access, plans and browser demo

Every plan, including the free REST plan, needs a verified email (a one-time code sent to the address). No passkey is needed. Plan quotas and integration entitlements are stated on the [current catalogue](https://aionanalytics.in/apis) and are not repeated here. Free API keys are self-service on the [subscription page](https://aionanalytics.in/subscribe/indian-market-intelligence), with a consented device check (one free key per device) and per-network limits. Developer access can also be requested: email contact@aionanalytics.in with the subject "Developer API access: Indian Market Intelligence".

**Availability:** current key availability and plans are stated on the [API catalogue](https://aionanalytics.in/apis); check it before relying on new key issuance.

The [website browser demo](https://aionanalytics.in/demo/key?product=imi) is separate from an API key and is **not** an API entitlement. A demo key needs a verified email (one-time code) and the consented device check; no passkey is needed. The key gives a fixed total of headline analyses that does not renew, and a shared-network ceiling applies. The demo key page states the current numbers.

## Errors, retries and real-time integration

An application can invoke the API promptly after **its own source or event queue** produces a headline, but IMI provides no streaming transport, scheduled monitoring or latency SLA. See [event-driven workflow and safe handler](../README.md#event-driven-or-near-real-time-integration).

Treat missing authorization (401/403), quota/rate rejection (429), invalid input, upstream failures and malformed responses as distinct application states. Use bounded retries and preserve the original event identifier. Never turn a failure into a neutral/positive market signal.

**Pending deployment:** the isolated Phase 3/Release A candidate sanitizes raw upstream error details and changes passkey registration behavior, but these are **not deployed**. Do not document proposed response codes or registration grants as the active server contract.

## Privacy, provenance and limits

The caller must be authorized to supply its text and must preserve its own primary source. Live request/retention and optional downstream processor configuration have not been fully verified. Submit only necessary content; do not assume private data can be retained or redistributed without the relevant agreement. The hosted inference engine, weights, taxonomy coefficients, training scripts, internal rule/assignment fields and billing implementation are proprietary and are not part of this repository.

IMI output is informational context for human-reviewed use, not an investment recommendation, broker execution instruction, guaranteed classification or market-return forecast.
