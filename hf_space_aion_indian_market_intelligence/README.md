---
title: AION Indian Market Intelligence
emoji: 📊
colorFrom: blue
colorTo: indigo
sdk: gradio
app_file: app.py
pinned: false
short_description: Hosted API product information; see website for current demo terms.
---

# AION Indian Market Intelligence — Space source and public entry point

AION IMI is a hosted, API-key-governed intelligence service for **caller-supplied** Indian financial headlines. This repository copy is **not** the authoritative demo or entitlement contract.

**Important release discrepancy:** The accompanying `app.py` is a **legacy Gradio implementation** with an independent daily rate-limit banner, obsolete API hostname and obsolete registration link. The current website demo has a **separate allowance** (verified email, one free key per device, a shared-network ceiling; no passkey since 8 December 2026). Do not publish or describe the local Gradio app as equivalent to that website demo without a technical migration, authorization and fresh provider-native tests.

Current user-facing entry points:

- [IMI model information](https://aionanalytics.in/models/indian-market-intelligence)
- [Browse the demo gallery](https://aionanalytics.in/demo/imi)
- [Current demo-key access](https://aionanalytics.in/demo/key)
- [API catalogue and registration status](https://aionanalytics.in/apis)
- [Canonical README and integration diagrams](https://github.com/AION-Analytics-India/aion-indian-market-intelligence/blob/main/README.md)

The published REST endpoint is `POST https://api.aionanalytics.in/v1/analyze`, with entitled `X-API-Key`. It accepts one headline and optional publication time/body. The published Python client 1.0.11 does not accept `body=`; the separate MCP 1.0.6 wrapper returns only `sector_vector`. No local inference or model weights are distributed.

**Publication gate:** Check the *actual live Hugging Face Space* at its own commit and runtime before uploading this source. A Space status of RUNNING does not prove authenticated inference, a quota allowance or correct access links. Source-only editing does not update the remote Space. New passkey enrollment was temporarily unavailable on 10 November 2026.
