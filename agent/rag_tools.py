from strands import tool

from retriever import KnowledgeRetriever


class RAGTools:
    def __init__(self):
        self.retriever = KnowledgeRetriever()

    def get_tools(self):
        return [self.retrieve_context]

    @tool
    def retrieve_context(self, query: str, top_k: int = 3) -> dict:
        """
        Retrieve relevant chunks from the knowledge base.

        Args:
            query: Search query for retrieving relevant document chunks.
            top_k: Number of chunks to retrieve.
        """
        chunks = self.retriever.retrieve(query=query, top_k=top_k)

        if not chunks:
            return {
                "query": query,
                "has_results": False,
                "num_results": 0,
                "chunks": [],
                "message": "No relevant context found."
            }

        results = []

        for chunk in chunks:
            results.append({
                "source": chunk.metadata.get("source", "unknown"),
                "chunk_id": chunk.metadata.get("chunk_id", "unknown"),
                "distance": chunk.distance,
                "content": chunk.text
            })

        return {
            "query": query,
            "has_results": True,
            "num_results": len(results),
            "chunks": results
        }