# =============================================================================
# AION Project: AION SectorMap
# File: __init__.py
# Description: NSE Ticker to Sector/Industry Mapping Package
# License: AION Proprietary Licence (see LICENSE); earlier copies Apache-2.0
#
# Copyright 2026 AION Contributors
#
# AION Proprietary Licence: see LICENSE in this package.
# Copies taken before 10 December 2026 were released under Apache-2.0 and keep that licence.
#
# AION Attribution: This file is part of the AION ecosystem.
# Please visit https://github.com/aion for more information.
# =============================================================================
"""
AION SectorMap - NSE Ticker to Sector/Industry Mapping.

This package provides comprehensive mapping of NSE (National Stock Exchange of India)
ticker symbols to their corresponding sectors, industries, business groups, and
Group Identification Numbers (GIN).

Features:
    - Map 591+ NSE listed companies to sectors and industries
    - Business group identification with GIN codes
    - Pandas DataFrame integration for batch processing
    - Reverse lookups (sector → tickers)
    - Graceful handling of unknown tickers

Example:
    >>> from aion_sectormap import SectorMapper
    >>> mapper = SectorMapper()
    >>> mapper.get_sector('RELIANCE')
    'Oil, Gas & Consumable Fuels'
    >>> mapper.get_industry('TCS')
    'Software & Services'
    >>> mapper.get_group('HDFCBANK')
    'HDFC Bank Limited'

Classes:
    SectorMapper: Main class for sector/company/group mappings.

Data:
    The package includes a comprehensive JSON database with mappings for all
    NSE listed companies sourced from official NSE group companies data.
"""

from typing import List

from .mapper import SectorMapper

__version__ = "0.1.0"
__author__ = "AION Contributors"
__license__ = "LicenseRef-AION-Proprietary"

__all__: List[str] = [
    "SectorMapper",
    "__version__",
]
