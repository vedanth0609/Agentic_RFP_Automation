# tests/test_pipeline.py
import json
import os
import pytest

# Import agents from the src package
from src.sales_agent import SalesAgent
from src.technical_agent import TechnicalAgent
from src.pricing_agent import PricingAgent
from src.master_agent import MasterAgent


ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DATA_DIR = os.path.join(ROOT, "data")
RFP_FILE = os.path.join(DATA_DIR, "rfp_sample.txt")
PRODUCTS_CSV = os.path.join(DATA_DIR, "products.csv")
TESTING_CSV = os.path.join(DATA_DIR, "testing_cost.csv")


def test_sales_agent_parses_rfp():
    sa = SalesAgent()
    details = sa.extract_rfp_details(RFP_FILE)

    # Basic structure checks
    assert isinstance(details, dict)
    assert "Product" in details
    assert "Quantity" in details
    assert isinstance(details.get("Quantity"), int)
    assert isinstance(details.get("Tests", []), list)


def test_technical_agent_matches_and_returns_best():
    sa = SalesAgent()
    rfp = sa.extract_rfp_details(RFP_FILE)

    ta = TechnicalAgent()
    best, matches = ta.match_specs(rfp, PRODUCTS_CSV)

    assert isinstance(matches, list)
    assert best is not None
    # Best match should include these keys
    assert "SKU_ID" in best and "Spec_Match_%" in best and "Price_per_meter" in best
    # Spec match should be a number between 0 and 100
    assert 0 <= float(best["Spec_Match_%"]) <= 100


def test_pricing_agent_calculates_total_cost():
    sa = SalesAgent()
    rfp = sa.extract_rfp_details(RFP_FILE)

    ta = TechnicalAgent()
    best, _ = ta.match_specs(rfp, PRODUCTS_CSV)

    pa = PricingAgent()
    cost = pa.calculate_price(best, rfp, TESTING_CSV)

    assert isinstance(cost, dict)
    assert "Product_Cost" in cost and "Testing_Cost" in cost and "Total_Cost" in cost
    assert cost["Total_Cost"] >= cost["Product_Cost"]  # total should be >= product cost


def test_master_agent_end_to_end_creates_proposal(tmp_path):
    # Run pipeline and write to a temp output file
    master = MasterAgent()
    proposal = master.process_rfp(RFP_FILE, PRODUCTS_CSV, TESTING_CSV)

    assert isinstance(proposal, dict)
    assert "RFP_Details" in proposal
    assert "Best_Match" in proposal
    assert "Pricing_Summary" in proposal

    # Basic sanity checks on pricing
    pricing = proposal["Pricing_Summary"]
    assert pricing.get("Total_Cost", 0) > 0

    # Optionally write JSON to tmp_path to ensure serialization works
    out = tmp_path / "proposal.json"
    with open(out, "w", encoding="utf-8") as f:
        json.dump(proposal, f, indent=2)

    assert out.exists()
