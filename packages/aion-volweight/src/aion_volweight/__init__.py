# Copyright 2026 AION Analytics
#
# AION Proprietary Licence: see LICENSE in this package.
# Copies taken before 10 December 2026 were released under Apache-2.0 and keep that licence.
"""
AION VolWeight - VIX-based sentiment confidence adjustment.

This package provides utilities for adjusting sentiment confidence scores
based on market volatility regimes using the VIX (Volatility Index).

AION Ecosystem
"""

from .volweight import (
    VIXRegime,
    get_regime,
    get_multiplier,
    adjust_confidence,
    weight_confidence,
    VIXRegimeConfig,
)

__version__ = "0.1.0"
__author__ = "AION Analytics"
__all__ = [
    "VIXRegime",
    "get_regime",
    "get_multiplier",
    "adjust_confidence",
    "weight_confidence",
    "VIXRegimeConfig",
]
