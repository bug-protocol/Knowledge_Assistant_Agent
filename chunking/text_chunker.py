from models.document_models import Document, Chunk


class TextChunker:
    def __init__(self, chunk_size: int, chunk_overlap: int):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

        if self.chunk_overlap >= self.chunk_size:
            raise ValueError("chunk_overlap must be smaller than chunk_size")

    def chunk_document(self, document: Document) -> list[Chunk]:
        chunks = []
        start = 0
        chunk_id = 1

        while start < len(document.text):
            end = start + self.chunk_size
            chunk_text = document.text[start:end].strip()

            if chunk_text:
                source = document.metadata.get("source", "unknown")

                chunk = Chunk(
                    id=f"{source}_chunk_{chunk_id}",
                    text=chunk_text,
                    metadata={
                        **document.metadata,
                        "chunk_id": chunk_id
                    }
                )

                chunks.append(chunk)

            start += self.chunk_size - self.chunk_overlap
            chunk_id += 1

        return chunks

    def chunk_documents(self, documents: list[Document]) -> list[Chunk]:
        all_chunks = []

        for document in documents:
            chunks = self.chunk_document(document)
            all_chunks.extend(chunks)

        return all_chunks