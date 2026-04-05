from pypdf import PdfReader
import io

def extract_text(source):
    """
    Extract text from a PDF.

    source can be:
    - file path (string)
    - uploaded file bytes
    """

    # Case 1: source is file path
    if isinstance(source, str):
        reader = PdfReader(source)

    # Case 2: source is uploaded file bytes
    else:
        pdf_stream = io.BytesIO(source)
        reader = PdfReader(pdf_stream)

    text = ""

    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text

    return text