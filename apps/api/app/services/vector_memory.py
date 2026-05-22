from typing import Any

from app.core.config import get_settings
from app.services.llm_gateway import get_embedding_model


class VectorMemoryService:
    def __init__(self) -> None:
        self.settings = get_settings()

    def _get_embeddings(self) -> list[float]:
        return []

    def upsert(self, namespace: str, item_id: str, text: str, metadata: dict[str, Any]) -> None:
        if not text:
            return
        try:
            provider = self.settings.vector_store_provider.lower()
            embedding = get_embedding_model().embed_query(text)
            if provider == "pinecone" and self.settings.pinecone_api_key and self.settings.pinecone_index:
                from pinecone import Pinecone

                client = Pinecone(api_key=self.settings.pinecone_api_key)
                index = client.Index(self.settings.pinecone_index)
                index.upsert(
                    vectors=[{"id": f"{namespace}:{item_id}", "values": embedding, "metadata": metadata | {"text": text}}],
                    namespace=namespace,
                )
                return

            import chromadb

            client = chromadb.HttpClient(host=self.settings.chroma_host.replace("http://", "").split(":")[0], port=int(self.settings.chroma_host.rsplit(":", 1)[-1]))
            collection = client.get_or_create_collection(self.settings.chroma_collection)
            collection.upsert(
                ids=[f"{namespace}:{item_id}"],
                embeddings=[embedding],
                documents=[text],
                metadatas=[metadata | {"namespace": namespace}],
            )
        except Exception:
            return

    def search(self, namespace: str, query: str, limit: int = 5) -> list[dict[str, Any]]:
        if not query:
            return []
        try:
            provider = self.settings.vector_store_provider.lower()
            embedding = get_embedding_model().embed_query(query)
            if provider == "pinecone" and self.settings.pinecone_api_key and self.settings.pinecone_index:
                from pinecone import Pinecone

                client = Pinecone(api_key=self.settings.pinecone_api_key)
                index = client.Index(self.settings.pinecone_index)
                result = index.query(vector=embedding, top_k=limit, namespace=namespace, include_metadata=True)
                return [match.metadata or {} for match in result.matches]

            import chromadb

            client = chromadb.HttpClient(host=self.settings.chroma_host.replace("http://", "").split(":")[0], port=int(self.settings.chroma_host.rsplit(":", 1)[-1]))
            collection = client.get_or_create_collection(self.settings.chroma_collection)
            result = collection.query(query_embeddings=[embedding], n_results=limit)
            documents = result.get("documents", [[]])[0]
            metadatas = result.get("metadatas", [[]])[0]
            return [
                {"text": document, **(metadata or {})}
                for document, metadata in zip(documents, metadatas, strict=False)
            ]
        except Exception:
            return []
