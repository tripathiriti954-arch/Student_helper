from langchain_text_splitters import RecursiveCharacterTextSplitter


def create_chunks(documents, metadatas):

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = text_splitter.create_documents(
        documents,
        metadatas=metadatas
    )

    print("\nTotal Chunks:", len(chunks))

    for i, chunk in enumerate(chunks[:3], start=1):
        print(f"\n--- Chunk {i} ---")
        print(chunk.page_content)

    return chunks