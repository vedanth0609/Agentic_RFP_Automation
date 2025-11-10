import pandas as pd

class TechnicalAgent:
    """
    The TechnicalAgent compares the RFP specifications with the company's
    product catalog and identifies the best matching SKU.
    """

    def match_specs(self, rfp_details: dict, product_csv: str):
        """
        Reads the product catalog (CSV) and calculates a simple match percentage
        for each product based on how many attributes align with the RFP.

        Args:
            rfp_details (dict): Extracted details from the RFP file
            product_csv (str): Path to the product catalog CSV

        Returns:
            tuple: (best_match, all_matches)
        """
        try:
            df = pd.read_csv(product_csv)
        except FileNotFoundError:
            print(f"❌ Error: Product catalog not found at {product_csv}")
            return None, []

        matches = []

        for _, row in df.iterrows():
            match_score = 0
            total_fields = 4  # Product type, Voltage, Size, Insulation

            # --- Matching logic (simple equal-weight comparison) ---
            if "Product" in rfp_details:
                rfp_product = rfp_details["Product"].lower()
                if rfp_product.split()[0] in str(row["Cable_Type"]).lower():
                    match_score += 1

            if rfp_details.get("Voltage", "").lower() == str(row["Voltage"]).lower():
                match_score += 1

            if rfp_details.get("Size", "").lower() == str(row["Size"]).lower():
                match_score += 1

            if rfp_details.get("Insulation", "").lower() == str(row["Insulation"]).lower():
                match_score += 1

            match_percent = round((match_score / total_fields) * 100, 2)

            matches.append({
                "SKU_ID": row["SKU_ID"],
                "Cable_Type": row["Cable_Type"],
                "Spec_Match_%": match_percent,
                "Price_per_meter": float(row["Price_per_meter"])
            })

        # Sort by best match first, then by price
        matches.sort(key=lambda x: (-x["Spec_Match_%"], x["Price_per_meter"]))

        best_match = matches[0] if matches else None

        return best_match, matches
