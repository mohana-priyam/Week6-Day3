from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)


class SpecialistAgent:

    def __init__(self, name, system_prompt, tools):
        self.name = name
        self.system_prompt = system_prompt
        self.tools = tools

    def run(self, request):

        if self.name == "research":
            return f"Research agent processing: {request}"

        elif self.name == "writing":
            return f"Writing agent preparing content: {request}"

        elif self.name == "data-lookup":
            return f"Data agent retrieving information: {request}"

        else:
            return f"Fallback agent: Please clarify your request."


class Router:

    def __init__(self):

        self.agents = {
            "research": SpecialistAgent(
                "research",
                "Research facts, news and company information.",
                ["search_web", "summarize"]
            ),

            "writing": SpecialistAgent(
                "writing",
                "Write emails, reports and professional content.",
                ["draft", "proofread"]
            ),

            "data-lookup": SpecialistAgent(
                "data-lookup",
                "Retrieve counts and structured business data.",
                ["database_query", "count_records"]
            )
        }

        self.fallback = SpecialistAgent(
            "fallback",
            "Handle unknown requests.",
            ["clarification"]
        )

    def classify(self, request):

        text = request.lower()

        research_words = [
            "news", "research", "information",
            "market", "competitor", "background"
        ]

        writing_words = [
            "write", "email", "draft",
            "follow-up", "proofread", "proposal"
        ]

        data_words = [
            "how many", "count", "tickets",
            "total", "records", "status"
        ]

        scores = {
            "research": sum(word in text for word in research_words),
            "writing": sum(word in text for word in writing_words),
            "data-lookup": sum(word in text for word in data_words)
        }

        highest = max(scores.values())

        if highest == 0:
            return "fallback"

        winners = [
            name for name, score in scores.items()
            if score == highest
        ]

        if len(winners) != 1:
            return "fallback"

        return winners[0]

    def route(self, request):

        category = self.classify(request)

        if category == "fallback":
            agent = self.fallback
        else:
            agent = self.agents[category]

        return category, agent.run(request)


def main():

    router = Router()

    test_requests = [
        ("Find news about Acme", "research"),
        ("Research latest market trends", "research"),
        ("Find competitor background information", "research"),

        ("Write a follow-up email", "writing"),
        ("Draft a project proposal", "writing"),
        ("Proofread this email", "writing"),

        ("How many open tickets?", "data-lookup"),
        ("Count total customer records", "data-lookup"),
        ("Show status of support tickets", "data-lookup")
    ]

    output = []
    correct = 0

    output.append("TASK 1: ROUTER PATTERN")
    output.append("=" * 50)

    for request, expected in test_requests:

        chosen, result = router.route(request)

        if chosen == expected:
            correct += 1
            status = "PASS"
        else:
            status = "FAIL"

        line = f"'{request}' -> {chosen} | {status}"

        print(line)
        output.append(line)

    accuracy = (correct / len(test_requests)) * 100

    summary = (
        f"\nRouting accuracy: "
        f"{correct}/{len(test_requests)} ({accuracy:.0f}%)"
    )

    print(summary)
    output.append(summary)

    unknown = "Can you help me?"

    category, result = router.route(unknown)

    print(f"\nUnknown request -> {category}")
    output.append(f"\nUnknown request -> {category}")
    output.append(result)

    file_path = OUTPUT_DIR / "task1_output.txt"

    file_path.write_text(
        "\n".join(output),
        encoding="utf-8"
    )

    print("\nOutput saved successfully!")


if __name__ == "__main__":
    main()



