
from app.ingestion.pdf_loader import extract_pdf_text

file_path = "uploaded_documents/sample_library_system.pdf"

pages = extract_pdf_text(file_path)

for page in pages:

    print(f"\nPage: {page['page_number']}")

    print("Content:")

    print(page["content"])
