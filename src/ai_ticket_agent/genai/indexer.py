from langchain_core.documents import Document
from langchain_qdrant import QdrantVectorStore

from ai_ticket_agent.genai.embeding import EmbeddingModel, build_embedding_model


def chunk_indexer(
    documents: list[Document],
    embeddings: EmbeddingModel | None = None,
    path: str = "data/qdrant_storage/",
    collection_name: str = "knowledge_base",
) -> int:

    if not documents:
        return 0

    model = embeddings or build_embedding_model()

    store = QdrantVectorStore.from_documents(
        documents,
        model,
        path=path,
        collection_name=collection_name,
        force_recreate=True,
    )
    try:
        return store.client.count(collection_name).count

    finally:
        store.client.close()
