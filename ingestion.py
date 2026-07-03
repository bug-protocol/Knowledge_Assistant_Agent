from config import Config

from loaders.loader_factory import LoaderFactory
from chunking.text_chunker import TextChunker
from embeddings.embedding_manager import EmbeddingManager
from vectorDB.chroma_store import ChromaVectorStore


class DocumentIngestor:
    def __init__(self):
        self.docs_dir = Config.DOCS_DIR

        self.chunker = TextChunker(
            chunk_size=Config.CHUNK_SIZE,
            chunk_overlap=Config.CHUNK_OVERLAP
        )

        self.embedding_manager = EmbeddingManager(
            model_name=Config.EMBEDDING_MODEL
        )

        self.vector_store = ChromaVectorStore(
            persist_directory=Config.VECTOR_STORE_DIR,
            collection_name=Config.COLLECTION_NAME
        )

    def load_documents(self):
        documents = []

        for file_path in self.docs_dir.iterdir():
            if file_path.is_file():
                try:
                    loader = LoaderFactory.get_loader(file_path)
                    document = loader.load(file_path)
                    documents.append(document)
                    print(f"Loaded: {file_path.name}")

                except ValueError as e:
                    print(f"Skipped: {file_path.name} | {e}")

        return documents

    def run(self, reset: bool = True):
        print("Starting ingestion...")

        documents = self.load_documents()

        if not documents:
            print("No supported documents found.")
            return

        chunks = self.chunker.chunk_documents(documents)
        print(f"Total chunks created: {len(chunks)}")

        texts = [chunk.text for chunk in chunks]
        embeddings = self.embedding_manager.embed_texts(texts)

        for chunk, embedding in zip(chunks, embeddings):
            chunk.embedding = embedding

        if reset:
            self.vector_store.clear_collection()
            print("Existing vector collection cleared.")

        self.vector_store.add_chunks(chunks)

        print("Ingestion completed.")
        print(f"Total vectors stored: {self.vector_store.count()}")


if __name__ == "__main__":
    ingestor = DocumentIngestor()
    ingestor.run(reset=True)