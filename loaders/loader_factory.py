from pathlib import Path

from loaders.text_loader import TextLoader
from loaders.markdown_loader import MarkdownLoader
from loaders.pdf_loader import PDFLoader


class LoaderFactory:
    @staticmethod
    def get_loader(file_path: Path):
        extension = file_path.suffix.lower()

        if extension == ".txt":
            return TextLoader()

        if extension in [".md", ".markdown"]:
            return MarkdownLoader()

        if extension == ".pdf":
            return PDFLoader()

        raise ValueError(f"Unsupported file type: {extension}")