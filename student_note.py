from pypdf import PdfReader

from chunking import create_chunks
from embeddings import generate_embeddings
from storage import store_embeddings


# STEP 1: LOAD PDF
reader = PdfReader("Machine Learning.pdf")

print("Total Pages:", len(reader.pages))

documents = []
metadatas = []

for i, page in enumerate(reader.pages, start=1):

    text = page.extract_text() or ""

    documents.append(text)
    metadatas.append({
        "page": i,
        "source": "Machine Learning.pdf"
    })

print("PDF text extracted successfully!")


# STEP 2: CHUNKING
chunks = create_chunks(documents, metadatas)


# STEP 3: EMBEDDINGS
chunk_texts, embeddings = generate_embeddings(chunks)


# STEP 4: STORAGE
store_embeddings(chunks, chunk_texts, embeddings)

print("\nRAG document processing completed!")