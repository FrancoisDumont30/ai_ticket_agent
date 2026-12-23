from contextlib import closing

import pytest
from langchain_core.documents import Document
from langchain_core.embeddings import DeterministicFakeEmbedding
from qdrant_client import QdrantClient

from ai_ticket_agent.genai.indexing import chunk_indexer

fake_embedding = DeterministicFakeEmbedding(size=3)


# 1. Deux chunks
@pytest.fixture
def documents():
    return [
        Document(
            page_content="# Billing FAQ\n## How do I get an invoice?"
            "Invoices are available in the customer area.",
            metadata={
                "doc_title": "Billing FAQ",
                "question": "How do I get an invoice?",
                "source": "faq_billing.md",
            },
        ),
        Document(
            page_content="# Billing FAQ\n## Refund delay"
            "Un remboursement est effectué sous 10 jours.",
            metadata={
                "doc_title": "Billing FAQ",
                "question": "Refund delay",
                "source": "faq_billing.md",
            },
        ),
        Document(
            page_content="# Account FAQ\n## Reset password"
            "Click on forgot password on the login page.",
            metadata={
                "doc_title": "Account FAQ",
                "question": "Reset password",
                "source": "faq_account.md",
            },
        ),
    ]


def test_chunk_indexer_returns_zero_for_empty_input(tmp_path):
    doc = []
    result = chunk_indexer(
        doc, embeddings=fake_embedding, path=str(tmp_path), collection_name="test_indexing"
    )

    assert result == 0


# test_nombre_de_points	3 documents	3
def test_chunk_indexer_indexes_all_documents(tmp_path, documents):
    result = chunk_indexer(
        documents, embeddings=fake_embedding, path=str(tmp_path), collection_name="test_indexing"
    )

    assert result == 3


# test_pas_de_doublons 2 indexations des 3 mêmes documents	3
def test_chunk_indexer_is_idempotent_on_duplicate_ingestion(tmp_path, documents):

    chunk_indexer(
        documents, embeddings=fake_embedding, path=str(tmp_path), collection_name="test_indexing"
    )

    chunk_indexer(
        documents, embeddings=fake_embedding, path=str(tmp_path), collection_name="test_indexing"
    )

    client = QdrantClient(path=str(tmp_path))
    res = client.count(collection_name="test_indexing", exact=True)
    client.close()
    assert res.count == 3


# Suppression des 3 documents, quand ingestions de 2 nouveaux.
def test_chunk_indexer_prunes_removed_documents(tmp_path, documents):

    # Ingest 3 documents
    chunk_indexer(
        documents, embeddings=fake_embedding, path=str(tmp_path), collection_name="test_indexing"
    )

    with closing(QdrantClient(path=str(tmp_path))) as client:
        points1, _ = client.scroll("test_indexing", with_vectors=False)
        id1 = [i.id for i in points1]

    # Replacment by 2 documents
    doc2 = documents[:-1]
    chunk_indexer(
        doc2, embeddings=fake_embedding, path=str(tmp_path), collection_name="test_indexing"
    )

    with closing(QdrantClient(path=str(tmp_path))) as client:
        points2, _ = client.scroll("test_indexing", with_vectors=False)
        id2 = [i.id for i in points2]
        res = client.count(collection_name="test_indexing", exact=True)

    # Assertion
    assert res.count == 2
    assert len(id1) == 3

    for id in id1:
        assert id not in id2


# test_metadonnees
def test_metadata_values(tmp_path, documents):

    doc = [documents[0]]

    chunk_indexer(
        doc, embeddings=fake_embedding, path=str(tmp_path), collection_name="test_indexing"
    )

    with closing(QdrantClient(path=str(tmp_path))) as client:
        points, _ = client.scroll("test_indexing", with_vectors=False)

        content = points[0].payload["page_content"]
        doc_title = points[0].payload["metadata"]["doc_title"]
        source = points[0].payload["metadata"]["source"]

    assert (
        content == "# Billing FAQ\n## How do I get an invoice?"
        "Invoices are available in the customer area."
    )
    assert doc_title == "Billing FAQ"
    assert source == "faq_billing.md"
