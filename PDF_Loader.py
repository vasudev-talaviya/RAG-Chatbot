from langchain_community.document_loaders import PyMuPDFLoader
from pathlib import Path

# Step - 1 (PDF Loader)

def PDF_Loaders(file_path):

    documents = []

    for pdf_file in Path(file_path).glob("*.pdf"):

        loader = PyMuPDFLoader(str(pdf_file))
        documents.extend(loader.load())

        print(f"Loaded: {pdf_file.name}")

    return documents

