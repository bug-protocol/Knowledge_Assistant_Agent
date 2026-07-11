from pathlib import Path
import os

from dotenv import load_dotenv

load_dotenv()


class Config:
    """
    Central configuration for the Knowledge Assistant.
    """

    BASE_DIR = Path(__file__).resolve().parent

    DOCS_DIR = BASE_DIR / "docs"
    VECTOR_STORE_DIR = BASE_DIR / "vector_store"

    EMBEDDING_MODEL = os.getenv(
        "EMBEDDING_MODEL",
        "all-MiniLM-L6-v2"
    )

    COLLECTION_NAME = os.getenv(
        "COLLECTION_NAME",
        "knowledge_assistant"
    )

    TOP_K = int(os.getenv("TOP_K", 3))

    CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", 500))
    CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", 100))
    MAX_DISTANCE = float(os.getenv("MAX_DISTANCE", 1.2))
    
    CLINICAL_TRIALS_API_URL = os.getenv(
    "CLINICAL_TRIALS_API_URL",
    "https://clinicaltrials.gov/api/v2"
)

    CLINICAL_TRIALS_PAGE_SIZE = int(
        os.getenv("CLINICAL_TRIALS_PAGE_SIZE", 5)
    )