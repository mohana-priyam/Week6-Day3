


import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent

DATA_FILE = BASE_DIR / "company_data.json"


# ==========================================
# TOOL REGISTRY
# ==========================================

TOOL_REGISTRY = {}


def register_tool(name, function, risk_level):

    TOOL_REGISTRY[name] = {
        "function": function,
        "risk_level": risk_level
    }

    print(
        f"Registered tool: {name} | "
        f"Risk Level: {risk_level}"
    )


# ==========================================
# LOAD MOCK COMPANY DATA
# ==========================================

def load_company_data():

    with open(
        DATA_FILE,
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)


# ==========================================
# MOCK WEB SEARCH TOOL
# ==========================================

def search_company(name):

    company_data = load_company_data()

    matched_company = next(
        (
            company for company in company_data
            if name.lower() in company.lower()
        ),
        None
    )

    if not matched_company:

        return {
            "news": [],
            "products": [],
            "pain_points": [],
            "message": "Company not found"
        }

    return company_data[matched_company]


# ==========================================
# MOCK LINKEDIN ENRICHMENT - BONUS
# ==========================================

def enrich_linkedin(prospect):

    contact = prospect["contact_name"]
    company = prospect["company"]
    industry = prospect["industry"]

    return {
        "contact_name": contact,
        "company": company,
        "linkedin_summary": (
            f"{contact} is a mock professional contact "
            f"associated with {company} in the {industry} industry."
        )
    }


# ==========================================
# REGISTER TOOLS
# ==========================================

register_tool(
    "search_company",
    search_company,
    "READ"
)

register_tool(
    "enrich_linkedin",
    enrich_linkedin,
    "READ"
)


# ==========================================
# TOOL EXECUTION
# ==========================================

def execute_tool(tool_name, *args):

    if tool_name not in TOOL_REGISTRY:

        raise ValueError("Tool not registered")

    tool = TOOL_REGISTRY[tool_name]

    if tool["risk_level"] != "READ":

        raise PermissionError("Tool is not READ-only")

    return tool["function"](*args)

