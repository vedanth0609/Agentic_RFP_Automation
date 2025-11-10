class SalesAgent:
    """
    The SalesAgent reads an RFP (Request for Proposal) file and extracts
    key details like product type, voltage, insulation, and quantity.
    This data will be passed to other agents for matching and cost estimation.
    """

    def extract_rfp_details(self, filepath: str) -> dict:
        """Extracts structured information from a simple text-based RFP file."""
        details = {}

        try:
            with open(filepath, "r", encoding="utf-8") as file:
                for line in file:
                    if ":" in line:
                        key, value = line.strip().split(":", 1)
                        details[key.strip()] = value.strip()

            # Convert numeric quantity safely
            if "Quantity" in details:
                try:
                    details["Quantity"] = int(details["Quantity"])
                except ValueError:
                    print("⚠️ Warning: Quantity value should be a number. Setting it to 0.")
                    details["Quantity"] = 0

            # Convert comma-separated test names into a list
            if "Tests" in details and isinstance(details["Tests"], str):
                details["Tests"] = [t.strip() for t in details["Tests"].split(",")]

        except FileNotFoundError:
            print(f"❌ Error: Could not find RFP file at {filepath}")
        except Exception as e:
            print(f"❌ Unexpected error while reading RFP: {e}")

        return details
