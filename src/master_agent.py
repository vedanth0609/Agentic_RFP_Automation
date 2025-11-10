# src/master_agent.py

from src.sales_agent import SalesAgent
from src.technical_agent import TechnicalAgent
from src.pricing_agent import PricingAgent


class MasterAgent:
    """
    MasterAgent coordinates the three sub-agents:
    - SalesAgent: Reads and extracts client RFP requirements
    - TechnicalAgent: Finds the closest product match from the catalog
    - PricingAgent: Calculates total cost for the proposed solution

    This creates a full automated RFP-to-proposal workflow.
    """

    def __init__(self):
        self.sales_agent = SalesAgent()
        self.technical_agent = TechnicalAgent()
        self.pricing_agent = PricingAgent()

    def process_rfp(self, rfp_file: str, product_csv: str, testing_csv: str) -> dict:
        """
        Runs the complete RFP automation process:
        1. Extract RFP details from text file
        2. Match product specifications
        3. Compute total pricing

        Args:
            rfp_file (str): Path to RFP text file
            product_csv (str): Path to product catalog CSV
            testing_csv (str): Path to testing cost CSV

        Returns:
            dict: Combined proposal summary
        """

        print("\n🔹 Step 1: Extracting RFP Details...")
        rfp_details = self.sales_agent.extract_rfp_details(rfp_file)
        if not rfp_details:
            print("⚠️ No details found in RFP. Please check the file format.")
            return {}

        print("✅ RFP Details Extracted Successfully!")
        for key, value in rfp_details.items():
            print(f"   {key}: {value}")

        print("\n🔹 Step 2: Matching Product Specifications...")
        best_match, all_matches = self.technical_agent.match_specs(rfp_details, product_csv)
        if not best_match:
            print("⚠️ No product match found for the given specs.")
            return {}

        print("✅ Best Match Identified:", best_match["Cable_Type"])
        print(f"   Match Accuracy: {best_match['Spec_Match_%']}%")

        print("\n🔹 Step 3: Calculating Final Proposal Cost...")
        pricing_summary = self.pricing_agent.calculate_price(best_match, rfp_details, testing_csv)
        if not pricing_summary:
            print("⚠️ Pricing calculation failed.")
            return {}

        print("✅ Pricing Calculated Successfully!")
        print(f"   Total Cost: ₹{pricing_summary['Total_Cost']:,}")

        # Combine all sections into a single final dictionary
        final_proposal = {
            "RFP_Details": rfp_details,
            "Best_Match": best_match,
            "Pricing_Summary": pricing_summary
        }

        print("\n📦 Final Proposal Generated Successfully!")
        return final_proposal
