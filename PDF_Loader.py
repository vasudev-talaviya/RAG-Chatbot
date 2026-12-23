from langchain_community.document_loaders import PyMuPDFLoader
from pathlib import Path

# Step - 1 (PDF Loader)

def PDF_Loaders(file_path):

    documents = []

    for pdf_file in Path(file_path).glob("*.pdf"):

        loader = PyMuPDFLoader(str(pdf_file))

        for page in loader.lazy_load():

            content = page.page_content.strip()

            if not content:
                continue

            page.page_content = content

            page.metadata = {
                "book_name": page.metadata.get("title") or pdf_file.stem,
                "author": page.metadata.get("author") or "Unknown",
                "page_number": page.metadata["page"] + 1,
                "source": str(pdf_file)
            }

            documents.append(page)

    return documents
