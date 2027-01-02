from llama_index.core import Document
from llama_index.core.node_parser import SentenceSplitter
from llama_index.core.schema import BaseNode


def split_documents(
    documents: list[Document]
) -> list[BaseNode]:

    if not documents:
        raise ValueError("No documents to process.")

    splitter = SentenceSplitter(
        chunk_size=512,
        chunk_overlap=50
    )

    nodes = splitter.get_nodes_from_documents(
        documents
    )

    return nodes