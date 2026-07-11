from strands import tool

from external_sources.clinical_trials_client import ClinicalTrialsClient


class ClinicalTrialsTools:
    def __init__(self):
        self.client = ClinicalTrialsClient()

    def get_tools(self):
        return [self.search_clinical_trials]

    @tool
    def search_clinical_trials(
        self,
        query: str,
        max_results: int = 5
    ) -> dict:
        """
        Search ClinicalTrials.gov for current clinical studies.

        Args:
            query: Disease, condition, treatment, intervention, or research topic.
            max_results: Maximum number of studies to return.
        """

        try:
            studies = self.client.search_studies(
                query=query,
                page_size=max_results
            )

        except (ValueError, RuntimeError) as exc:
            return {
                "query": query,
                "has_results": False,
                "num_results": 0,
                "studies": [],
                "error": str(exc)
            }

        if not studies:
            return {
                "query": query,
                "has_results": False,
                "num_results": 0,
                "studies": [],
                "message": "No matching clinical trials were found."
            }

        return {
            "query": query,
            "has_results": True,
            "num_results": len(studies),
            "studies": studies
        }