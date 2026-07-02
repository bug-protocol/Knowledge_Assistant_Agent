from pathlib import Path
from pypdf import PdfReader
from loaders.base_loader import BaseLoader


class PDFLoader(BaseLoader):
    def load(self, file_path: Path) -> dict:
        reader = PdfReader(str(file_path))
        pages_text = []

        for page_number, page in enumerate(reader.pages, start=1):
            text = page.extract_text() or ""

            if text.strip():
                pages_text.append(f"\n--- Page {page_number} ---\n{text}")

        return {
            "text": "\n".join(pages_text),
            "metadata": {
                "source": file_path.name,
                "file_type": file_path.suffix,
                "total_pages": len(reader.pages)
            }
        }