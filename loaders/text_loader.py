from pathlib import Path
from loaders.base_loader import BaseLoader
from models.document_models import Document


class TextLoader(BaseLoader):
    def load(self, file_path: Path) -> Document:
        text = file_path.read_text(encoding="utf-8")

        return Document(
            text=text,
            metadata={
                "source": file_path.name,
                "file_type": file_path.suffix
            }
        )