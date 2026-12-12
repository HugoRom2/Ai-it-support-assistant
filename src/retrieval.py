import faiss
import numpy as np

from sentence_transformers import SentenceTransformer
from src.ingestion import load_documents, chunk_documents

MODEL_NAME = "all-MiniLM-L6-v2"

class KnowledgeRetriever:

    def __init__(self):

        print("Loading knowledge base...")

        documents = load_documents()
        self.chunks = chunk_documents(documents)

        if not self.chunks:
            raise ValueError("No Document chunks found.")

        print("Loading embedding model...")

        self.model = SentenceTransformer(
            MODEL_NAME,
            device ="cpu"
        )
        texts = [
            chunk["content"]
            for chunk in self.chunks
        ]

        print("Generating document embedings...")

        embeddings = self.model.encode(
            texts,
            normalize_embeddings=True
        )

        embeddings = np.asarray(
            embeddings,
            dtype=np.float32
        )
        dimension = embeddings.shape[1]
        self.index = faiss.IndexFlatIP(dimension)

        self.index.add(embeddings)

        print(f"Vectorsindexed: {self.index.ntotal}")
        print(f"Vector dimensions: {dimension}")

    def search(self, query, top_k=3, min_score=0.30):
        query_embedding = self.model.encode(
            [query],
            normalize_embeddings=True
        )

        query_embedding = np.asarray(
            query_embedding,
            dtype=  np.float32
        )

        top_k = min(top_k, self.index.ntotal)

        scores, indices = self.index.search(
            query_embedding,
            top_k
        )

        results = []

        for score, index in zip(scores[0], indices[0]):
            if index == -1 or score < min_score:
                continue

            chunk = self.chunks[index]

            results.append({
                "source": chunk["source"],
                "content": chunk["content"],
                "score":float(score)
            })
        return results

def main():
    retriever = KnowledgeRetriever()

    question = input(
        "\nEnter your search query: "
    ).strip()

    if not question:
        print("please entera valid query.")
        return

    results = retriever.search(question)
    if not results:
        print("\nNo relevant documents found.")
        return

    for rank, result in enumerate(results, start=1):
        print(f"\n--- Result {rank} ---")
        print(f"Source: {result['source']}")
        print(f"Similarity: {result['score']:.4f}")
        print(result["content"])

if __name__ == "__main__":
    main()