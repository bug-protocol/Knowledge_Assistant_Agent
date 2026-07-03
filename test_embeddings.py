from config import Config
from embeddings.embedding_manager import EmbeddingManager


class EmbeddingTester:
    def __init__(self):
        self.embedding_manager = EmbeddingManager(Config.EMBEDDING_MODEL)

    def run(self):
        text = "Transformers use attention mechanisms to understand relationships between tokens."

        embedding = self.embedding_manager.embed_text(text)

        print(f"Model used: {Config.EMBEDDING_MODEL}")
        print(f"Embedding dimension: {len(embedding)}")
        print("First 10 values:")
        print(embedding[:10])


if __name__ == "__main__":
    tester = EmbeddingTester()
    tester.run()