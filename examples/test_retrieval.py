from rag.document_loader import load_pdf
from rag.text_processor import split_documents
from rag.vector_index import build_vector_index
from rag.query_engine import retrieve_context


documents = load_pdf(
    "documents/sample_lecture.pdf"
)

print("Documents loaded:", len(documents))

nodes = split_documents(documents)

print("Chunks created:", len(nodes))

# Limit chunks during initial testing
test_nodes = nodes[:5]

print("Building vector index...")

index = build_vector_index(test_nodes)

print("Vector index ready!")

question = input("\nEnter your question: ")

results = retrieve_context(
    index,
    question
)

for i, result in enumerate(results, start=1):

    print(f"\n--- Result {i} ---")

    print("Score:", result.score)

    print("Text:", result.node.get_content())

    print("Source:", result.node.metadata)