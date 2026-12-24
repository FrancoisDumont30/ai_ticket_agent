from langchain_core.documents import Document
from langchain_qdrant import QdrantVectorStore

from ai_ticket_agent.core.config import get_settings
from ai_ticket_agent.genai.embedding import EmbeddingModel, build_embedding_model

cfg = get_settings()


def chunk_indexer(
    documents: list[Document],
    embeddings: EmbeddingModel | None = None,
    path: str | None = None,
    collection_name: str | None = None,
) -> int:

    cfg = get_settings()
    resolved_path = path if path is not None else cfg.qdrant_path
    resolved_collection = collection_name if collection_name is not None else cfg.qdrant_collection

    if not documents:
        return 0

    model = embeddings or build_embedding_model()

    store = QdrantVectorStore.from_documents(
        documents,
        model,
        path=resolved_path,
        collection_name=resolved_collection,
        force_recreate=True,
    )
    try:
        return store.client.count(resolved_collection).count

    finally:
        store.client.close()
