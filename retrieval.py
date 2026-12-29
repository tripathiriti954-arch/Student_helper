import chromadb


def retrieve_chunks(query_embedding):

    # Connect to existing ChromaDB
    client = chromadb.PersistentClient(
        path="./chroma_db"
    )

    # Access existing collection
    collection = client.get_collection(
        name="machine_learning"
    )

    # Search for relevant chunks
    results = collection.query(
        query_embeddings=[
            query_embedding.tolist()
        ],
        n_results=4
    )

    print("\nRelevant chunks retrieved!")

    return results