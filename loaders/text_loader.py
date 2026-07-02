from pathlib import Path
from loaders.base_loader import BaseLoader


class TextLoader(BaseLoader):
    def load(self, file_path: Path) -> dict:
        text = file_path.read_text(encoding="utf-8")

        return {
            "text": text,
            "metadata": {
                "source": file_path.name,
                "file_type": file_path.suffix
            }
        }