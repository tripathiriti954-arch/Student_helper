from sentence_transformers import SentenceTransformer


def generate_embeddings(chunks):

    # Load embedding model
    embedding_model = SentenceTransformer(
        "all-MiniLM-L6-v2"
    )

    # Extract text from chunks
    chunk_texts = [
        chunk.page_content for chunk in chunks
    ]

    # Generate embeddings
    embeddings = embedding_model.encode(chunk_texts)

    print("\nTotal Embeddings:", len(embeddings))
    print("Embedding Dimensions:", embeddings.shape)

    return chunk_texts, embeddings