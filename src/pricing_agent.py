import pandas as pd

class PricingAgent:
    """
    PricingAgent is responsible for calculating the total proposal cost.
    It combines product cost (based on matched SKU) and testing costs
    as per the client's RFP (Request for Proposal).
    """

    def calculate_price(self, sku_match: dict, rfp_details: dict, testing_csv: str) -> dict:
        """
        Calculates total pricing for the proposal.

        Args:
            sku_match (dict): Best matching SKU details from TechnicalAgent
            rfp_details (dict): Extracted details from SalesAgent
            testing_csv (str): Path to the testing cost CSV file

        Returns:
            dict: Summary of product cost, testing cost, and total cost
        """

        if not sku_match:
            print("⚠️ No matching SKU found. Cannot calculate price.")
            return {}

        # Step 1: Load testing cost data
        try:
            tests_df = pd.read_csv(testing_csv)
        except FileNotFoundError:
            print(f"❌ Error: Could not find testing cost file at {testing_csv}")
            return {}

        # Step 2: Calculate Product Cost
        quantity = float(rfp_details.get("Quantity", 0))
        price_per_meter = float(sku_match.get("Price_per_meter", 0))
        product_cost = quantity * price_per_meter

        # Step 3: Calculate Testing Cost
        rfp_tests = [t.strip().lower() for t in rfp_details.get("Tests", [])]
        tests_df["test_lower"] = tests_df["Test_Type"].str.lower()

        selected_tests = tests_df[tests_df["test_lower"].isin(rfp_tests)]
        total_testing_cost = selected_tests["Cost"].sum()

        # Step 4: Compute Final Total
        total_cost = product_cost + total_testing_cost

        # Step 5: Return formatted cost summary
        cost_summary = {
            "Product_Cost": round(product_cost, 2),
            "Testing_Cost": round(total_testing_cost, 2),
            "Total_Cost": round(total_cost, 2)
        }

        return cost_summary
