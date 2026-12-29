import chromadb

# Create ChromaDB client
client = chromadb.PersistentClient(path="./chroma_db")

# Create collection
collection = client.get_or_create_collection(
    name="machine_learning"
)

# Store chunks and embeddings
collection.add(
    ids=[str(i) for i in range(len(chunks))],
    documents=chunk_texts,
    embeddings=embeddings.tolist()
)

print("Chunks stored successfully!")