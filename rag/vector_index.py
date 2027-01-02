from llama_index.core import VectorStoreIndex
from llama_index.core.schema import BaseNode

from rag.embedding_model import GeminiEmbedding

from config import (
    GEMINI_API_KEY,
    GEMINI_EMBEDDING_MODEL
)


def create_embedding_model() -> GeminiEmbedding:

    if not GEMINI_API_KEY:
        raise ValueError("Missing Gemini API key.")

    if not GEMINI_EMBEDDING_MODEL:
        raise ValueError("Missing embedding model.")

    return GeminiEmbedding(
        model_name=GEMINI_EMBEDDING_MODEL
    )


def build_vector_index(
    nodes: list[BaseNode]
) -> VectorStoreIndex:

    if not nodes:
        raise ValueError("No document chunks provided.")

    embedding_model = create_embedding_model()

    index = VectorStoreIndex(
        nodes,
        embed_model=embedding_model
    )

    return index