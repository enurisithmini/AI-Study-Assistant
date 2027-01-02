from pathlib import Path
from pypdf import PdfReader
from pypdf.errors import PdfReadError
from llama_index.core import Document

MAX_FILE_SIZE = 20 * 1024 * 1024  # 20 MB


def load_pdf(file_path: str) -> list[Document]:

    path = Path(file_path)

    if not path.is_file():
        raise ValueError("PDF file does not exist.")

    if path.suffix.lower() != ".pdf":
        raise ValueError("Only PDF files are supported.")

    if path.stat().st_size > MAX_FILE_SIZE:
        raise ValueError("PDF file size cannot exceed 20 MB.")

    documents = []

    try:
        reader = PdfReader(path)

        if reader.is_encrypted:
            raise ValueError("Encrypted PDFs are not supported.")

        for page_number, page in enumerate(
            reader.pages,
            start=1
        ):
            text = page.extract_text() or ""
            text = text.strip()

            if not text:
                continue

            document = Document(
                text=text,
                metadata={
                    "file_name": path.name,
                    "page_number": page_number
                }
            )

            documents.append(document)

    except PdfReadError as error:
        raise ValueError(
            "Unable to read the PDF. It may be corrupted."
        ) from error

    except OSError as error:
        raise ValueError(
            "Unable to access the PDF file."
        ) from error

    if not documents:
        raise ValueError(
            "No extractable text found in the PDF."
        )

    return documents