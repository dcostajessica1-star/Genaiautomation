
import fitz  # PyMuPDF


def extract_pdf_text(file_path: str):

    document = fitz.open(file_path)

    extracted_pages = []

    for page_number, page in enumerate(document):

        text = page.get_text("text")

        extracted_pages.append({
            "page_number": page_number + 1,
            "content": text.strip()
        })

    document.close()

    return extracted_pages
