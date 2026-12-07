import asyncio
import time
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

AUDIT_LOG = []


# ==========================================
# MOCK SUB-AGENTS
# ==========================================

async def company_news_agent(fail=False):

    name = "Company News Agent"
    await asyncio.sleep(3)

    if fail:
        raise Exception("News service unavailable")

    result = {
        "news": [
            "Company expansion announced",
            "New business partnership"
        ]
    }

    return name, result


async def products_agent(fail=False):

    name = "Products Agent"
    await asyncio.sleep(3.1)

    if fail:
        raise Exception("Product information unavailable")

    result = {
        "products": [
            "Cloud Platform",
            "Analytics Software",
            "Automation Tools"
        ]
    }

    return name, result


async def leadership_agent(fail=False):

    name = "Leadership Agent"
    await asyncio.sleep(3)

    if fail:
        raise Exception("Leadership information unavailable")

    result = {
        "leadership": [
            "CEO: John Smith",
            "CTO: David Brown"
        ]
    }

    return name, result


# ==========================================
# SEQUENTIAL EXECUTION
# ==========================================

async def run_sequential():

    print("\nSEQUENTIAL EXECUTION")
    print("=" * 45)

    start = time.perf_counter()

    agents = [
        company_news_agent,
        products_agent,
        leadership_agent
    ]

    results = []

    for agent in agents:

        name, result = await agent()

        results.append((name, result))

        print(f"{name} completed")

    total_time = time.perf_counter() - start

    return results, total_time


# ==========================================
# PARALLEL EXECUTION
# ==========================================

async def run_parallel(fail_agent=None):

    print("\nPARALLEL EXECUTION")
    print("=" * 45)

    start = time.perf_counter()

    tasks = [
        company_news_agent(
            fail=(fail_agent == "news")
        ),
        products_agent(
            fail=(fail_agent == "products")
        ),
        leadership_agent(
            fail=(fail_agent == "leadership")
        )
    ]

    names = [
        "Company News Agent",
        "Products Agent",
        "Leadership Agent"
    ]

    results = await asyncio.gather(
        *tasks,
        return_exceptions=True
    )

    successful_results = {}

    for name, result in zip(names, results):

        if isinstance(result, Exception):

            message = f"{name} FAILED: {result}"

            print(message)
            AUDIT_LOG.append(message)

        else:

            agent_name, output = result

            successful_results[agent_name] = output

            message = f"{agent_name}: {output}"

            print(message)
            AUDIT_LOG.append(message)

    total_time = time.perf_counter() - start

    return successful_results, total_time


# ==========================================
# MOCK FINAL LLM AGGREGATION
# ==========================================

def final_llm_call(results):

    print("\nFINAL LLM AGGREGATION")
    print("=" * 45)

    expected = 3
    received = len(results)

    summary = [
        "COMPANY RESEARCH SUMMARY",
        "",
        f"Summary produced with {received}/3 sources."
    ]

    if "Company News Agent" in results:

        summary.append(
            f"Company News: {results['Company News Agent']['news']}"
        )

    else:

        summary.append("Company News: Missing")

    if "Products Agent" in results:

        summary.append(
            f"Products: {results['Products Agent']['products']}"
        )

    else:

        summary.append("Products: Missing")

    if "Leadership Agent" in results:

        summary.append(
            f"Leadership: {results['Leadership Agent']['leadership']}"
        )

    else:

        summary.append("Leadership: Missing")

    if received < expected:

        summary.append(
            "WARNING: Summary generated with partial information."
        )

    return "\n".join(summary)


# ==========================================
# MAIN PROGRAM
# ==========================================

async def main():

    output = []

    # Sequential test
    sequential_results, sequential_time = (
        await run_sequential()
    )

    # Parallel test
    parallel_results, parallel_time = (
        await run_parallel()
    )

    # Aggregate parallel results
    summary = final_llm_call(parallel_results)

    print(summary)

    # Failed agent demonstration
    print("\nPARTIAL FAILURE TEST")
    print("=" * 45)

    failed_results, _ = await run_parallel(
        fail_agent="leadership"
    )

    failure_summary = final_llm_call(failed_results)

    print(failure_summary)

    # Performance comparison
    comparison = f"""
PERFORMANCE COMPARISON

Sequential: {sequential_time:.1f} seconds
Parallel: {parallel_time:.1f} seconds

Time saved: {sequential_time - parallel_time:.1f} seconds

Parallel execution is faster because independent agents
execute concurrently.
"""

    print(comparison)

    output.append("TASK 3 - PARALLEL SUB-AGENTS")
    output.append("=" * 50)
    output.append(summary)
    output.append(failure_summary)
    output.append(comparison)

    # Save output
    output_file = OUTPUT_DIR / "task3_output.txt"

    output_file.write_text(
        "\n\n".join(output),
        encoding="utf-8"
    )

    # Save audit log
    audit_file = OUTPUT_DIR / "audit_log.txt"

    audit_file.write_text(
        "\n".join(AUDIT_LOG),
        encoding="utf-8"
    )

    print("Output saved successfully!")
    print(output_file)
    print(audit_file)


if __name__ == "__main__":
    asyncio.run(main())

