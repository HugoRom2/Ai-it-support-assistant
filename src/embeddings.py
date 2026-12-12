from sentence_transformers import SentenceTransformer
MODEL_NAME = "all-MiniLM-L6-v2"
def main():
    print("loading embedding model...", flush=True)

    model = SentenceTransformer(
        MODEL_NAME,
        device="cpu"
    )
    sentences = [
        "My Account is locked",
        "I cannot sign in after failed login attempt",
        "The VPN connection is not working",
        "I need to reset my password."

    ]
    print("Generating embeddings...")

    embeddings = model.encode(
        sentences,
        normalize_embeddings=True
    )
    print("\nEmbedding shape:", embeddings.shape)
    print("\nFirst 10 values of the first embedding:")
    print(embeddings[0][:10])
    similarities = embeddings @ embeddings.T

    print("\nSimilarity matrix:")
    print(similarities.round(3))
if __name__=="__main__":
    main()
