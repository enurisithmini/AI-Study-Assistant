import asyncio

from llama_index.core.embeddings import BaseEmbedding
from services.llm_service import get_client
from config import GEMINI_EMBEDDING_MODEL


class GeminiEmbedding(BaseEmbedding):

    def _generate_embedding(self, text: str) -> list[float]:

        if not text.strip():
            raise ValueError("Embedding text cannot be empty.")

        client = get_client()

        response = client.models.embed_content(
            model=self.model_name,
            contents=text
        )

        if not response.embeddings:
            raise ValueError("No embedding generated.")

        values = response.embeddings[0].values

        if not values:
            raise ValueError("Embedding vector is empty.")

        return list(values)

    def _get_text_embedding(self, text: str) -> list[float]:

        return self._generate_embedding(text)

    def _get_query_embedding(self, query: str) -> list[float]:

        return self._generate_embedding(query)

    async def _aget_query_embedding(
        self, query: str
    ) -> list[float]:

        return await asyncio.to_thread(
            self._get_query_embedding, query
        )