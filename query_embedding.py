from sentence_transformers import SentenceTransformer


def generate_query_embedding(query):

    # Load embedding model
    embedding_model = SentenceTransformer(
        "all-MiniLM-L6-v2"
    )

    # Convert query into vector
    query_embedding = embedding_model.encode(query)

    print("Query embedding generated!")
    print("Embedding dimensions:", query_embedding.shape)

    return query_embedding