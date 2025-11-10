"""
Agentic RFP Automation - src package.

This package contains the core agents used for the RFP automation demo:
- sales_agent:    SalesAgent (RFP parsing)
- technical_agent: TechnicalAgent (spec matching)
- pricing_agent:  PricingAgent (cost calculation)
- master_agent:   MasterAgent (orchestrator)

Note:
Keep this file minimal to avoid heavy imports or circular import issues.
Import classes from their modules (e.g. `from src.sales_agent import SalesAgent`)
or use relative imports inside package modules (e.g. `from .sales_agent import SalesAgent`).
"""

__all__ = [
    "sales_agent",
    "technical_agent",
    "pricing_agent",
    "master_agent",
]

__version__ = "0.1.0"
