import json
from Agent import Agent
from Embedding import Embedding_Model
from Vector_db import Vector_DB


# Step - 1 (Embedding Model)

embedding_model = Embedding_Model()


# Step - 2 (Load Vector Database)

vector_store = Vector_DB(embedding_model)


# Step - 3 (Initialize Agent)

agent = Agent()


# Step - 4 (User Query)

user_query = input("Enter your question: ")


# Step - 5 (Retrieve Relevant Chunks)

results = vector_store.similarity_search(
    query=user_query,
    k=5
)


# Step - 6 (Prepare Structured Context)

context = [
    {
        "book_name": doc.metadata.get("book_name"),
        "page_number": doc.metadata.get("page_number"),
        "author": doc.metadata.get("author"),
        "related_context": doc.page_content
    }
    for doc in results
]


# Examine Retrieved Context

print(json.dumps(context, indent=4, ensure_ascii=False))


# Step - 7 (Generate Answer)

response = agent.invoke({
    "question": user_query,
    "context": json.dumps(context, ensure_ascii=False)
})


# Step - 8 (Final JSON Response)

print(json.dumps(response, indent=4, ensure_ascii=False))