from config import Config
from loaders.loader_factory import LoaderFactory
from chunking.text_chunker import TextChunker


class ChunkerTester:
    def __init__(self):
        self.docs_dir = Config.DOCS_DIR
        self.chunker = TextChunker(
            chunk_size=Config.CHUNK_SIZE,
            chunk_overlap=Config.CHUNK_OVERLAP
        )

    def load_documents(self):
        documents = []

        for file_path in self.docs_dir.iterdir():
            if file_path.is_file():
                try:
                    loader = LoaderFactory.get_loader(file_path)
                    document = loader.load(file_path)
                    documents.append(document)
                except ValueError as e:
                    print(f"Skipping {file_path.name}: {e}")

        return documents

    def run(self):
        documents = self.load_documents()

        if not documents:
            print("No supported documents found.")
            return

        chunks = self.chunker.chunk_documents(documents)

        print(f"Documents loaded: {len(documents)}")
        print(f"Chunks created: {len(chunks)}")

        print("\nSample chunk:")
        print("-" * 80)
        print(chunks[0]["text"][:700])
        print("\nMetadata:")
        print(chunks[0]["metadata"])


if __name__ == "__main__":
    tester = ChunkerTester()
    tester.run()