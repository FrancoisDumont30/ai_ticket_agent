from unittest.mock import Mock

import pytest

from ai_ticket_agent.core.config import Settings
from ai_ticket_agent.genai import ingest


def _configure_ingest(monkeypatch, folder, api_key=None):
    cfg = Settings(_env_file=None, knowledge_folder=folder, llm_api_key=api_key)
    monkeypatch.setattr(ingest, "get_settings", lambda: cfg)
    build_model = Mock()
    index_chunks = Mock()
    monkeypatch.setattr(ingest, "build_embedding_model", build_model)
    monkeypatch.setattr(ingest, "chunk_indexer", index_chunks)
    return build_model, index_chunks


def test_ingest_reports_a_missing_faq_folder(tmp_path, monkeypatch):
    build_model, index_chunks = _configure_ingest(monkeypatch, tmp_path / "absent")

    with pytest.raises(FileNotFoundError, match="Dossier FAQ introuvable.*absent"):
        ingest.main()

    build_model.assert_not_called()
    index_chunks.assert_not_called()


def test_ingest_says_the_index_remains_unchanged_for_an_empty_folder(
    tmp_path, monkeypatch, capsys
):
    build_model, index_chunks = _configure_ingest(monkeypatch, tmp_path)

    ingest.main()

    message = capsys.readouterr().err
    assert str(tmp_path) in message
    assert "index existant reste inchangé" in message
    build_model.assert_not_called()
    index_chunks.assert_not_called()


def test_ingest_indexes_a_faq_when_present(tmp_path, monkeypatch, capsys):
    (tmp_path / "faq.md").write_text(
        "# FAQ\n## Où trouver ma facture ?\nDans votre compte.\n", encoding="utf-8"
    )
    build_model, index_chunks = _configure_ingest(monkeypatch, tmp_path, api_key="test-key")
    index_chunks.return_value = 1

    ingest.main()

    build_model.assert_called_once()
    index_chunks.assert_called_once()
    chunks, model = index_chunks.call_args.args
    assert [chunk.metadata["source"] for chunk in chunks] == ["faq.md"]
    assert model is build_model.return_value
    assert capsys.readouterr().out == "1\n"
