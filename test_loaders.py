from config import Config
from loaders.loader_factory import LoaderFactory


class LoaderTester:
    def __init__(self):
        self.docs_dir = Config.DOCS_DIR

    def run(self):
        files = list(self.docs_dir.iterdir())

        if not files:
            print("No documents found in docs folder.")
            return

        for file_path in files:
            if file_path.is_file():
                try:
                    loader = LoaderFactory.get_loader(file_path)
                    document = loader.load(file_path)

                    print("=" * 80)
                    print(f"Source: {document['metadata']['source']}")
                    print(f"Type: {document['metadata']['file_type']}")
                    print(f"Characters loaded: {len(document['text'])}")
                    print("Preview:")
                    print(document["text"][:500])

                except ValueError as e:
                    print(f"Skipping {file_path.name}: {e}")


if __name__ == "__main__":
    tester = LoaderTester()
    tester.run()