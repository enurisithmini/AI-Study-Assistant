from llama_index.core import VectorStoreIndex
from llama_index.core.schema import NodeWithScore
from services.llm_service import generate_response
from prompts.study_prompts import RAG_QA_PROMPT


def retrieve_context(
    index: VectorStoreIndex,
    question: str,
    top_k: int = 3
) -> list[NodeWithScore]:

    question = question.strip()

    if not question:
        raise ValueError("Question cannot be empty.")

    if type(top_k) is not int or top_k <= 0:
        raise ValueError("top_k must be a positive integer.")

    retriever = index.as_retriever(
        similarity_top_k=top_k
    )

    results = retriever.retrieve(question)

    return results

def build_context(
    results: list[NodeWithScore]
) -> str:

    sections = []

    for i, result in enumerate(
        results,
        start=1
    ):

        node = result.node

        file_name = node.metadata.get(
            "file_name",
            "Unknown document"
        )

        page_number = node.metadata.get(
            "page_number",
            "Unknown page"
        )

        section = (
            f"[Source {i}]\n"
            f"Document: {file_name}\n"
            f"Page: {page_number}\n"
            f"Content:\n{node.get_content()}"
        )

        sections.append(section)

    return "\n\n".join(sections)

def answer_question(
    index: VectorStoreIndex,
    question: str,
    top_k: int = 3
) -> dict:

    question = question.strip()

    if not question:
        raise ValueError("Question cannot be empty.")

    results = retrieve_context(
        index,
        question,
        top_k
    )

    if not results:
        return {
            "answer": (
                "No relevant document content was found."
            ),
            "sources": []
        }

    context = build_context(results)

    prompt = RAG_QA_PROMPT.format(
        context=context,
        question=question
    )

    answer = generate_response(prompt)

    sources = []

    for i, result in enumerate(
        results,
        start=1
    ):

        sources.append({
            "source_id": i,
            "file_name": result.node.metadata.get(
                "file_name"
            ),
            "page_number": result.node.metadata.get(
                "page_number"
            ),
            "score": result.score
        })

    return {
        "answer": answer,
        "sources": sources
    }