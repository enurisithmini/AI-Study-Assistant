from rag.vector_index import create_embedding_model

model = create_embedding_model()

embedding = model.get_text_embedding(
    "Machine learning is a branch of AI."
)

print("Vector dimensions:", len(embedding))
print("First five values:", embedding[:5])