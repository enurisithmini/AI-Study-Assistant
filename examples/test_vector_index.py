from rag.document_loader import load_pdf
from rag.text_processor import split_documents
from rag.vector_index import build_vector_index


documents = load_pdf(
    "documents/sample_lecture.pdf"
)

print("Documents loaded:", len(documents))

nodes = split_documents(documents)

print("Chunks created:", len(nodes))

# Use only three chunks for the initial test
test_nodes = nodes[:3]

print("Building vector index...")

index = build_vector_index(test_nodes)

print("Vector index created successfully!")
print("Indexed chunks:", len(test_nodes))