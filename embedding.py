from langchain_community.embeddings import FastEmbedEmbeddings

def Embedding_Model():

    embedding_model = FastEmbedEmbeddings(
        model_name="BAAI/bge-small-en-v1.5",
        batch_size=32,
        threads=4
    )

    return embedding_model