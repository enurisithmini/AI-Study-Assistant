from rag.document_loader import load_pdf
from rag.text_processor import split_documents


documents = load_pdf(
    "documents/sample_lecture.pdf"
)

nodes = split_documents(documents)

print("Documents:", len(documents))
print("Chunks:", len(nodes))

for node in nodes[:3]:
    print("\nChunk:")
    print(node.text)
    print("Metadata:", node.metadata)