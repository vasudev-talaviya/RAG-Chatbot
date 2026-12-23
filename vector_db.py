from pathlib import Path
from langchain_chroma import Chroma
from PDF_Loader import PDF_Loaders
from Chunks import Text_Splitter


# Initialize Vector Database

def Vector_DB(embedding_model):

    return Chroma(
        collection_name="personal_books",
        embedding_function=embedding_model,
        persist_directory="./chroma_db"
    )


# Add Only New PDFs

def Add_Chunks(vector_store, folder_path="./Books", batch_size=100):

    data = vector_store.get(include=["metadatas"])

    existing_pdfs = {
        Path(meta["source"]).name
        for meta in data["metadatas"]
        if meta and "source" in meta
    }

    for pdf_file in Path(folder_path).glob("*.pdf"):

        # Skip already indexed PDFs

        if pdf_file.name in existing_pdfs:
            print(f"Already Indexed: {pdf_file.name}")
            continue

        print(f"Processing: {pdf_file.name}")

        # Load PDF

        documents = PDF_Loaders(pdf_file)

        # Create Chunks

        chunks = Text_Splitter(documents)

        if not chunks:
            print(f"No text found: {pdf_file.name}")
            continue

        print("Total Chunks:", len(chunks))

        # Generate Embeddings and Store Chunks

        for i in range(0, len(chunks), batch_size):

            batch = chunks[i:i + batch_size]

            vector_store.add_documents(documents=batch)

            print(f"Stored: {i + len(batch)}/{len(chunks)}")

        print(f"Successfully Indexed: {pdf_file.name}")
        print("=" * 60)

    return vector_store