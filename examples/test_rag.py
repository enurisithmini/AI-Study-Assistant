from rag.document_loader import load_pdf
from rag.text_processor import split_documents
from rag.vector_index import build_vector_index
from rag.query_engine import answer_question


def main():

    documents = load_pdf(
        "documents/sample_lecture.pdf"
    )

    print("Documents loaded:", len(documents))

    nodes = split_documents(documents)

    print("Chunks created:", len(nodes))

    # Limit indexing during initial testing
    test_nodes = nodes[:5]

    print("\nBuilding vector index...")

    index = build_vector_index(test_nodes)

    print("Vector index ready!")

    print("\n" + "=" * 45)
    print("AI DOCUMENT QUESTION ANSWERING")
    print("=" * 45)

    print("Type 'exit' to stop.")

    while True:

        question = input("\nYour question: ").strip()

        if question.lower() == "exit":
            print("Goodbye!")
            break

        try:

            result = answer_question(
                index,
                question
            )

            print("\nAI Answer:")
            print(result["answer"])

            print("\nRetrieved sources:")

            for source in result["sources"]:

                print(
                    f"[Source {source['source_id']}] "
                    f"{source['file_name']} | "
                    f"Page: {source['page_number']}"
                )

        except ValueError as error:
            print("Validation error:", error)

        except Exception as error:
            print("Error:", error)


if __name__ == "__main__":
    main()