from retriever import KnowledgeRetriever


def main():
    retriever = KnowledgeRetriever()

    query = "What is self-attention?"
    results = retriever.retrieve(query)

    print("=" * 80)
    print(f"Query: {query}")
    print("=" * 80)

    for i, chunk in enumerate(results, start=1):
        print(f"\nResult {i}")
        print("-" * 50)
        print(f"Source   : {chunk.metadata['source']}")
        print(f"Chunk ID : {chunk.metadata['chunk_id']}")
        print(f"Distance : {chunk.distance:.4f}")
        print("\nContent:")
        print(chunk.text[:500])


if __name__ == "__main__":
    main()