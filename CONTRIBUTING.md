# Contributing to AION Indian Market Intelligence public integrations

This repository contains **public documentation, client/distribution material and separately licensed utility packages**. It does **not** contain the hosted proprietary model, inference engine, private taxonomy, live market feeds or production billing systems.

## Reporting discrepancies

Provide the affected file or public URL, published version and exact reproduction. For an economic interpretation or sector-sign issue, supply a traceable source or clearly identify the example as synthetic. Remove personal data, credentials and client-submitted confidential text.

Security issues should not be posted with exploit details in public issues. Use the project's approved private disclosure contact through [AION Analytics](https://aionanalytics.in/contact).

## Change workflow

1. Base proposed documentation changes on the latest IMI canonical [README](README.md), [API specification](docs/API_SPEC.md) and [documentation index](docs/INDEX.md).
2. State the published artifact/version. Do not infer runtime behavior from a newer, unreleased local file.
3. Test code snippets in a stubbed client environment; do not spend live free-tier quota or create production identities for documentation tests.
4. Preserve caller-supplied-input, demo/API quota, REST/Python/MCP, uncertainty and licensing distinctions.
5. Run a link, syntax and Mermaid validation pass for changed documentation. Do not mirror these docs as separately maintained sources in trading repositories.
6. Keep changes scoped and provide evidence; no inference, billing, trading or payment release is authorized by a documentation PR.

## Licensing

This repository, the Python API client and the `packages/` utilities are under the AION Proprietary Licence (see `LICENSE`, including its licence history for earlier releases). The hosted IMI model is proprietary and not distributed. The separately published MCP wrapper keeps its own AGPL-3.0-or-later licence in its own repository. Check the applicable file and obtain maintainer permission where required before reuse or contribution.

[Website](https://aionanalytics.in/) · [Public documentation index](docs/INDEX.md)
