import os
import sys
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

# Ensure src/ is discoverable
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
SRC_PATH = os.path.join(CURRENT_DIR, "src")
if SRC_PATH not in sys.path:
    sys.path.insert(0, SRC_PATH)

from src.master_agent import MasterAgent

console = Console()

def print_header():
    console.print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━", style="bold blue")
    console.print("🚀  RFP AUTOMATION PIPELINE", style="bold white on blue")
    console.print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━", style="bold blue")

def display_section(title, data_dict):
    table = Table(show_header=False, show_lines=False, padding=(0, 1))
    for key, value in data_dict.items():
        if isinstance(value, list):
            value = ", ".join(map(str, value))
        table.add_row(f"[cyan]{key}[/cyan]", str(value))
    console.print(f"\n[bold yellow]{title}[/bold yellow]")
    console.print(table)

def main():
    print_header()

    master = MasterAgent()
    result = master.process_rfp(
        rfp_file="data/rfp_sample.txt",
        product_csv="data/products.csv",
        testing_csv="data/testing_cost.csv"
    )

    console.print("\n📄 [bold green]RFP DETAILS[/bold green]")
    display_section("Details", result["RFP_Details"])

    console.print("\n⚙️ [bold green]BEST PRODUCT MATCH[/bold green]")
    display_section("Match", result["Best_Match"])

    console.print("\n💰 [bold green]PRICING SUMMARY[/bold green]")
    display_section("Pricing", result["Pricing_Summary"])

    console.print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━", style="bold blue")
    console.print("[bold green]✅ Proposal generated successfully![/bold green]")
    console.print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━", style="bold blue")


if __name__ == "__main__":
    main()

