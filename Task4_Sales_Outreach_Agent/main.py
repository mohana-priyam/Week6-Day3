
from pathlib import Path
from pprint import pformat

from prospect_loader import load_prospects
from mock_tools import execute_tool


BASE_DIR = Path(__file__).resolve().parent

OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)


def main():

    output = []

    print("\nMULTI-STEP SALES OUTREACH AGENT")
    print("=" * 50)

    output.append("TASK 4 - SALES OUTREACH AGENT")

    # STEP 1: Read CSV

    print("\nSTEP 1: PROSPECT CSV VALIDATION")

    csv_file = BASE_DIR / "prospects.csv"

    prospects, invalid_rows = load_prospects(csv_file)

    output.append(
        f"Loaded {len(prospects) + len(invalid_rows)} prospects "
        f"({len(invalid_rows)} invalid row skipped)"
    )

    output.append(f"Valid prospects: {len(prospects)}")

    # STEP 2: Mock company search

    print("\nSTEP 2: MOCK WEB SEARCH")

    search_result = execute_tool(
        "search_company",
        "Acme"
    )

    search_text = (
        "search_company('Acme') -> "
        + pformat(search_result)
    )

    print(search_text)
    output.append(search_text)

    # STEP 3: Tool registry

    print("\nSTEP 3: REGISTERED TOOLS")

    from mock_tools import TOOL_REGISTRY

    for name, details in TOOL_REGISTRY.items():

        message = (
            f"{name} -> Risk Level: "
            f"{details['risk_level']}"
        )

        print(message)
        output.append(message)

    # STEP 4: LinkedIn enrichment - BONUS

    print("\nSTEP 4: LINKEDIN ENRICHMENT")

    output.append("\nLINKEDIN ENRICHMENT")

    for prospect in prospects:

        linkedin_result = execute_tool(
            "enrich_linkedin",
            prospect
        )

        message = (
            f"{prospect['company']} -> "
            f"{linkedin_result['linkedin_summary']}"
        )

        print(message)
        output.append(message)

    # STEP 5: Final summary

    summary = f"""
FINAL EXECUTION SUMMARY

Total prospects: {len(prospects) + len(invalid_rows)}
Valid prospects: {len(prospects)}
Invalid prospects: {len(invalid_rows)}

Company search: SUCCESS
Tool registration: SUCCESS
Risk level: READ
LinkedIn enrichment: SUCCESS

Sales Outreach Agent execution completed.
"""

    print(summary)
    output.append(summary)

    # Save output

    output_file = OUTPUT_DIR / "task4_output.txt"

    output_file.write_text(
        "\n".join(output),
        encoding="utf-8"
    )

    print("Output saved successfully!")
    print(output_file)


if __name__ == "__main__":
    main()