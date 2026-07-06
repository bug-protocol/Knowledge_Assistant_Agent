from strands import Agent

from agent.rag_tools import RAGTools


class KnowledgeAgent:
    def __init__(self):
        self.rag_tools = RAGTools()
        self.agent = self._build_agent()

    def _build_agent(self):
        system_prompt = """
        You are a knowledge assistant that can answer questions based on the provided context.
        Following are the rules that you must follow when answering questions:
        1. Call retrieve_context before answering document-based questions.
        2. Inspect the retrieved chunks.
        3. If chunks are weak, missing, or unrelated, call retrieve_context again with a broader or rewritten query.
        4. Use at most 2 retrieval attempts.
        5. Answer only from retrieved chunks.
        6. If the answer is not found after retrieval, say:
        "I could not find this in the provided documents."
        7. Do not guess or use outside knowledge.

        Answer format:
        Answer:
        <clear grounded answer>

        Sources:
        - <file name>, chunk <chunk id>
        - <file name>, chunk <chunk id>
        """

        return Agent(
            system_prompt=system_prompt,
            tools=self.rag_tools.get_tools()
        )

    def ask(self, question: str):
        return self.agent(question)