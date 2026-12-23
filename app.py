from Embedding import Embedding_Model
from Vector_db import Vector_DB, Add_Chunks

# Step - 1 (Embedding Model)

embedding_model = Embedding_Model()

# Step - 2 (Initialize Vector Database)

vector_store = Vector_DB(embedding_model)

# Step - 3 (Add New Documents)

Add_Chunks(vector_store, "./Books")

print("Vector Database Ready")