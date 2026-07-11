from external_sources.clinical_trials_client import (
    ClinicalTrialsClient,
)


def main():
    client = ClinicalTrialsClient()

    studies = client.search_studies(
        query="artificial intelligence cancer",
        page_size=3
    )

    if not studies:
        print("No studies found.")
        return

    for index, study in enumerate(studies, start=1):
        print("=" * 80)
        print(f"Study {index}")
        print(f"NCT ID       : {study['nct_id']}")
        print(f"Title        : {study['title']}")
        print(f"Status       : {study['overall_status']}")
        print(f"Conditions   : {study['conditions']}")
        print(f"Interventions: {study['interventions']}")
        print(f"Source       : {study['source_url']}")
        print("\nSummary:")
        print(study["brief_summary"][:500])


if __name__ == "__main__":
    main()
