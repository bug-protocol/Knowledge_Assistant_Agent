from strands import Agent

from agent.rag_tools import RAGTools
from agent.clinical_trials_tools import ClinicalTrialsTools

class KnowledgeAgent:
    def __init__(self):
        self.rag_tools = RAGTools()
        self.clinical_trials_tools = ClinicalTrialsTools()
        self.agent = self._build_agent()

    def _build_agent(self):
        system_prompt = """
        You are a Knowledge Assistant with access to two knowledge sources:

        1. Local document knowledge base
        2. Live ClinicalTrials.gov study data

        Tool-selection rules:

        - Use retrieve_context for questions about the uploaded local documents,
        research papers, transformers, attention, RAG, and Agentic AI.

        - Use search_clinical_trials for questions asking about:
        clinical trials, studies, recruiting studies, medical interventions,
        treatments under investigation, diseases, eligibility, or study locations.

        - Use both tools when the question requires both background explanation
        and current clinical research.

        Grounding rules:

        1. Answer only from tool results.
        2. Do not invent medical claims or trial details.
        3. Clearly distinguish completed, recruiting, active, and unknown statuses.
        4. Mention that ClinicalTrials.gov listings are study records and do not prove
        that a treatment is safe or effective.
        5. If no useful result is found, say so clearly.
        6. Cite local documents using file name and chunk ID.
        7. Cite clinical studies using NCT ID and source URL.
        8. For medical questions, provide information only, not personal medical advice.

        Answer format:

        Answer:
        <clear answer>

        Sources:
        - <local filename>, chunk <chunk id>
        - <NCT ID>: <source URL>
        """

        tools = (
            self.rag_tools.get_tools()
            + self.clinical_trials_tools.get_tools()
        )

        return Agent(
            system_prompt=system_prompt,
            tools=tools
        )

    def ask(self, question: str):
        return self.agent(question)