from PDF_Loader import PDF_Loaders
from Chunks import Text_Splitter
from embedding import Embedding_Model

# Step - 1 (PDF Loader)

PDF_FILES = PDF_Loaders('./Books')

print("Total Pages:", len(PDF_FILES))

print("=" * 60)

# if len(PDF_FILES) > 20:

#     document = PDF_FILES[20]

#     print("Book Name:", document.metadata.get("book_name"))
#     print("Author:", document.metadata.get("author"))
#     print("Page Number:", document.metadata.get("page_number"))
#     print("Source:", document.metadata.get("source"))

# Step - 2  (Text Chunking)

chunks = Text_Splitter(PDF_FILES)

print("Total Chunks:", len(chunks))

print("=" * 60)

# Step - 3 (Embedding covert)

embedding_model = Embedding_Model()

print("Embedding Model Added Sucessfully")

print("="*60)

# Step - 4 (Vector DB Store)