from langchain_chroma import Chroma

def Vector_Store(chunks, embedding_model):

    vector_store = Chroma(
        collection_name="personal_books",
        embedding_function=embedding_model,
        persist_directory="./chroma_db"
    )

    if not vector_store.get(limit=1)["ids"]:

        print("Generating and storing embeddings...")

        batch_size = 100

        for i in range(0, len(chunks), batch_size):

            batch = chunks[i:i + batch_size]

            vector_store.add_documents(documents=batch)

            print(f"Stored {i + len(batch)}/{len(chunks)} chunks")

        print("Vector Database Created Successfully")

    else:
        print("Existing Vector Database Loaded")

    return vector_store