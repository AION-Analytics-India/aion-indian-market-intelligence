# Copyright 2026 AION Analytics
#
# AION Proprietary Licence: see LICENSE in this package.
# Copies taken before 10 December 2026 were released under Apache-2.0 and keep that licence.
"""
AION NewsImpact - Historical news impact analysis using semantic search.

This package provides utilities for analyzing the historical impact of
news headlines by finding semantically similar past headlines and their
market effects using FAISS vector search.

AION Ecosystem
"""

from .impact import NewsImpact, ImpactQueryResult

__version__ = "0.1.0"
__author__ = "AION Analytics"
__all__ = [
    "NewsImpact",
    "ImpactQueryResult",
]
