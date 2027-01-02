from rag.document_loader import load_pdf

documents = load_pdf("documents/sample_lecture.pdf")

print("Documents loaded:", len(documents))

for document in documents[:3]:
    print("\nText:")
    print(document.text[:300])

    print("Metadata:")
    print(document.metadata)