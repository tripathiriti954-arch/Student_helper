import chromadb


def store_embeddings(chunks, chunk_texts, embeddings):

    # Create ChromaDB client
    client = chromadb.PersistentClient(
        path="./chroma_db"
    )

    # Create collection
    collection = client.get_or_create_collection(
        name="machine_learning"
    )

    # Store chunks and embeddings
    collection.upsert(
        ids=[str(i) for i in range(len(chunks))],
        documents=chunk_texts,
        embeddings=embeddings.tolist(),
        metadatas=[chunk.metadata for chunk in chunks]
    )

    print("\nChunks stored successfully!")

    print("Total Stored Documents:", collection.count())

    return collection