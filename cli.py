from agent.knowledge_agent import KnowledgeAgent


class KnowledgeAssistantCLI:
    def __init__(self):
        self.agent = KnowledgeAgent()

    def run(self):
        print("=" * 80)
        print("Knowledge Assistant - Agentic RAG")
        print("Ask questions about your uploaded documents.")
        print("Type 'exit' or 'quit' to stop.")
        print("=" * 80)

        while True:
            question = input("\nAsk a question: ").strip()

            if question.lower() in ["exit", "quit"]:
                print("Goodbye!")
                break

            if not question:
                print("Please enter a question.")
                continue

            print("\nAnswer:")
            self.agent.ask(question)


if __name__ == "__main__":
    cli = KnowledgeAssistantCLI()
    cli.run()