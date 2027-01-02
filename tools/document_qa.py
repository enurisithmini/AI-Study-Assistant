from llama_index.core import VectorStoreIndex

from rag.document_loader import load_pdf
from rag.text_processor import split_documents
from rag.vector_index import build_vector_index
from rag.query_engine import answer_question


def prepare_document(
    file_path: str
) -> VectorStoreIndex:

    if not file_path.strip():
        raise ValueError("PDF path cannot be empty.")

    documents = load_pdf(file_path.strip())

    nodes = split_documents(documents)

    index = build_vector_index(nodes)

    return index


def ask_document(
    index: VectorStoreIndex,
    question: str
) -> dict:

    return answer_question(
        index,
        question
    )

