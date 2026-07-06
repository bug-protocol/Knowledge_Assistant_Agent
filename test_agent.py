from agent.knowledge_agent import KnowledgeAgent


def main():
    knowledge_agent = KnowledgeAgent()

    question = "Tell me about CMF Nothing 1?"

    response = knowledge_agent.ask(question)



if __name__ == "__main__":
    main()