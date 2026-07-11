from agent.knowledge_agent import KnowledgeAgent


def main():
    agent = KnowledgeAgent()

    questions = [
        "Find clinical trials related to artificial intelligence and breast cancer.",
        "Find recruiting studies for Alzheimer's disease.",
        "What is self-attention?",
        (
            "Explain attention models from my documents and find clinical "
            "trials using AI in medical imaging."
        )
    ]

    for question in questions:
        print("=" * 80)
        print(f"Question: {question}\n")
        agent.ask(question)
        print()


if __name__ == "__main__":
    main()