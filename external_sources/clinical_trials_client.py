from typing import Any

import requests

from config import Config


class ClinicalTrialsClient:
    def __init__(self):
        self.base_url = Config.CLINICAL_TRIALS_API_URL.rstrip("/")
        self.page_size = Config.CLINICAL_TRIALS_PAGE_SIZE

    def search_studies(
        self,
        query: str,
        page_size: int | None = None
    ) -> list[dict[str, Any]]:
        """
        Search ClinicalTrials.gov for studies related to a query.
        """

        if not query.strip():
            raise ValueError("Search query cannot be empty.")

        size = page_size or self.page_size

        params = {
            "query.term": query,
            "pageSize": size,
            "format": "json"
        }

        try:
            response = requests.get(
                f"{self.base_url}/studies",
                params=params,
                timeout=30
            )

            response.raise_for_status()
            data = response.json()

        except requests.Timeout as exc:
            raise RuntimeError(
                "ClinicalTrials.gov request timed out."
            ) from exc

        except requests.RequestException as exc:
            raise RuntimeError(
                f"ClinicalTrials.gov request failed: {exc}"
            ) from exc

        except ValueError as exc:
            raise RuntimeError(
                "ClinicalTrials.gov returned invalid JSON."
            ) from exc

        studies = data.get("studies", [])

        return [
            self._parse_study(study)
            for study in studies
        ]

    def _parse_study(self, study: dict[str, Any]) -> dict[str, Any]:
        protocol = study.get("protocolSection", {})

        identification = protocol.get(
            "identificationModule",
            {}
        )

        status = protocol.get(
            "statusModule",
            {}
        )

        conditions_module = protocol.get(
            "conditionsModule",
            {}
        )

        interventions_module = protocol.get(
            "armsInterventionsModule",
            {}
        )

        description_module = protocol.get(
            "descriptionModule",
            {}
        )

        contacts_module = protocol.get(
            "contactsLocationsModule",
            {}
        )

        nct_id = identification.get("nctId", "Unknown")
        title = identification.get(
            "briefTitle",
            "Title not available"
        )

        interventions = [
            {
                "name": intervention.get(
                    "name",
                    "Unknown"
                ),
                "type": intervention.get(
                    "type",
                    "Unknown"
                )
            }
            for intervention in interventions_module.get(
                "interventions",
                []
            )
        ]

        locations = [
            {
                "facility": location.get(
                    "facility",
                    "Unknown"
                ),
                "city": location.get(
                    "city",
                    "Unknown"
                ),
                "state": location.get(
                    "state",
                    ""
                ),
                "country": location.get(
                    "country",
                    "Unknown"
                )
            }
            for location in contacts_module.get(
                "locations",
                []
            )
        ]

        return {
            "nct_id": nct_id,
            "title": title,
            "overall_status": status.get(
                "overallStatus",
                "Unknown"
            ),
            "study_type": protocol.get(
                "designModule",
                {}
            ).get(
                "studyType",
                "Unknown"
            ),
            "conditions": conditions_module.get(
                "conditions",
                []
            ),
            "interventions": interventions,
            "brief_summary": description_module.get(
                "briefSummary",
                "Summary not available"
            ),
            "locations": locations,
            "source_url": (
                f"https://clinicaltrials.gov/study/{nct_id}"
            )
        }
