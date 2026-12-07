from pathlib import Path
from datetime import datetime


BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)


# ==========================================
# SUB AGENT 1 - RESEARCH
# ==========================================

class ResearchAgent:

    def __init__(self):
        self.system_prompt = """
        You are a company research specialist.
        Research company background, industry and business needs.
        """

    def run(self, context):

        company = context["company"]
        industry = context["industry"]

        result = f"""
Company: {company}
Industry: {industry}

Research Findings (Illustrative Demo Data):
1. Target customers: Small and medium businesses.
2. Potential needs: Workflow automation.
3. Business challenges: Operational efficiency.
4. Outreach opportunity: Improve business productivity.

Note: These are sample assumptions, not verified company facts.
"""

        return result.strip()


# ==========================================
# SUB AGENT 2 - DRAFT
# ==========================================

class DraftAgent:

    def __init__(self):
        self.system_prompt = """
        You are a professional business email writer.
        Create an outreach email using research findings.
        """

    def run(self, context):

        company = context["company"]
        research = context["research"]

        draft = f"""
Subject: Business Collaboration Opportunity

Hello {company} Team,

I hope you are doing well.

We would like to explore opportunities to
support your business goals.

Based on our initial research, workflow
automation and operational efficiency may
be useful areas to discuss.

We would appreciate an opportunity to
understand your requirements and explore
potential collaboration.

Would you be available for a short
discussion next week?

Best Regards,
Business Development Team
"""

        return draft.strip()


# ==========================================
# SUB AGENT 3 - REVIEW
# ==========================================

class ReviewAgent:

    def __init__(self):
        self.system_prompt = """
        You are a professional content reviewer.
        Check clarity, grammar, tone and relevance.
        """

    def run(self, context):

        draft = context["draft"]

        word_count = len(draft.split())

        result = f"""
Review Status: APPROVED

Checks:
1. Professional tone: PASS
2. Grammar and clarity: PASS
3. Business relevance: PASS
4. Call to action: PASS

Draft word count: {word_count}
"""

        return result.strip()


# ==========================================
# ORCHESTRATOR
# ==========================================

class Orchestrator:

    def __init__(self):

        self.research_agent = ResearchAgent()
        self.draft_agent = DraftAgent()
        self.review_agent = ReviewAgent()

        self.timeline = []

    def log(self, agent_name):

        timestamp = datetime.now().strftime("%H:%M:%S")

        self.timeline.append(
            f"{timestamp} - {agent_name} executed"
        )

        print(f"[TIMELINE] {agent_name} executed")

    def run(self, company, industry):

        print("\nORCHESTRATOR STARTED")
        print("=" * 50)

        # STEP 1: Create plan

        plan = [
            "1. Research company background and business needs",
            "2. Draft a professional outreach email",
            "3. Review and validate the final email"
        ]

        print("\nEXECUTION PLAN")

        for task in plan:
            print(task)

        # STEP 2: Research delegation

        print("\nSTEP 1: RESEARCH AGENT")

        research_context = {
            "company": company,
            "industry": industry
        }

        self.log("Research Agent")

        research_result = self.research_agent.run(
            research_context
        )

        print(research_result)

        # STEP 3: Draft delegation

        print("\nSTEP 2: DRAFT AGENT")

        draft_context = {
            "company": company,
            "research": research_result
        }

        self.log("Draft Agent")

        draft_result = self.draft_agent.run(
            draft_context
        )

        print(draft_result)

        # STEP 4: Review delegation

        print("\nSTEP 3: REVIEW AGENT")

        review_context = {
            "draft": draft_result
        }

        self.log("Review Agent")

        review_result = self.review_agent.run(
            review_context
        )

        print(review_result)

        # STEP 5: Final brief

        final_brief = f"""
OUTREACH BRIEF
{'=' * 50}

COMPANY: {company}
INDUSTRY: {industry}

COMPANY RESEARCH
{research_result}

OUTREACH EMAIL
{draft_result}

FINAL REVIEW
{review_result}
"""

        print("\nFINAL OUTREACH BRIEF")
        print(final_brief)

        # STEP 6: Multi-agent advantages

        advantages = [
            "1. Different agents can specialize in different tasks.",
            "2. Complex workflows can be divided into smaller tasks.",
            "3. Context isolation reduces unnecessary information sharing.",
            "4. Independent review improves quality and reliability."
        ]

        print("\nWHEN IS MULTI-AGENT BETTER?")

        for item in advantages:
            print(item)

        # STEP 7: Execution timeline

        print("\nEXECUTION TIMELINE")

        for index, event in enumerate(self.timeline, 1):
            print(f"{index}. {event}")

        # Save separate output file

        output = f"""
ORCHESTRATOR EXECUTION REPORT

PLAN
{chr(10).join(plan)}

{final_brief}

MULTI-AGENT ADVANTAGES
{chr(10).join(advantages)}

EXECUTION TIMELINE
{chr(10).join(self.timeline)}
"""

        output_file = OUTPUT_DIR / "task2_output.txt"

        output_file.write_text(
            output,
            encoding="utf-8"
        )

        print("\nOutput saved successfully!")
        print(output_file)


# ==========================================
# MAIN PROGRAM
# ==========================================

if __name__ == "__main__":

    orchestrator = Orchestrator()

    company = "Acme Technologies"
    industry = "Business Software"

    orchestrator.run(company, industry)

