from PDF_Loader import PDF_Loaders
from Chunks import Text_Splitter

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