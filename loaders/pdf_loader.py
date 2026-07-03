from pathlib import Path
from pypdf import PdfReader
from loaders.base_loader import BaseLoader
from models.document_models import Document


class PDFLoader(BaseLoader):
    def load(self, file_path: Path) -> Document:
        reader = PdfReader(str(file_path))
        # PdfReader expects string instead of path hence str
        
        pages_text = []

        for page_number, page in enumerate(reader.pages, start=1):
            # enumerates like
            # 1. page 1
            # 2. page 2...
            
            text = page.extract_text() or ""
            # extracts texts or returns empty string if no text is found

            if text.strip(): # remove extra spaces
                pages_text.append(f"\n--- Page {page_number} ---\n{text}")

        return Document(
            text="\n".join(pages_text),
            metadata={
                "source": file_path.name,
                "file_type": file_path.suffix,
                "total_pages": len(reader.pages)
            }
        )