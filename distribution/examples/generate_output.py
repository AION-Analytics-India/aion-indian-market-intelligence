#!/usr/bin/env python3
"""Generate a synthetic IMI *schema illustration*, with no network or inference.

This is NOT a captured API output, model quality evaluation, sector forecast,
trading recommendation, latency measurement or demonstration of the live engine.
For real usage see README.md and docs/API_SPEC.md in the IMI repository.
"""

import json


def main() -> None:
    illustrative_only = {
        "headline": "Synthetic demonstration only",
        "confidence": 0.65,
        "sector_vector": {
            "fictional_sector_a": 0.2,
            "fictional_sector_b": -0.1,
        },
        "vix_regime": None,
    }
    print("AION IMI — synthetic response-schema illustration (NOT inference)")
    print(json.dumps(illustrative_only, indent=2))
    print(
        "An actual API request requires an authorized X-API-Key, a caller-supplied "
        "headline and the hosted REST endpoint. No live feed or model is included."
    )


if __name__ == "__main__":
    main()
