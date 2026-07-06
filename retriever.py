from config import Config

from embeddings.embedding_manager import EmbeddingManager
from vectorDB.chroma_store import ChromaVectorStore
from models.document_models import RetrievedChunk


class KnowledgeRetriever:
    def __init__(self):
        self.embedding_manager = EmbeddingManager(
            model_name=Config.EMBEDDING_MODEL
        )

        self.vector_store = ChromaVectorStore(
            persist_directory=Config.VECTOR_STORE_DIR,
            collection_name=Config.COLLECTION_NAME
        )

    def retrieve(self, query: str, top_k: int | None = None) -> list[RetrievedChunk]:
        if top_k is None:
            top_k = Config.TOP_K

        query_embedding = self.embedding_manager.embed_text(query)

        results = self.vector_store.search(
            query_embedding=query_embedding,
            top_k=top_k
        )

        retrieved_chunks = []

        ids = results["ids"][0]
        documents = results["documents"][0]
        metadatas = results["metadatas"][0]
        distances = results["distances"][0]

        for chunk_id, text, metadata, distance in zip(
            ids, documents, metadatas, distances
        ):
            retrieved_chunks.append(
                RetrievedChunk(
                    id=chunk_id,
                    text=text,
                    metadata=metadata,
                    distance=distance
                )
            )

        retrieved_chunks = [
            chunk for chunk in retrieved_chunks
            if chunk.distance is not None and chunk.distance <= Config.MAX_DISTANCE
        ]

        return retrieved_chunks