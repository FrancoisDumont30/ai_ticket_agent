from pathlib import Path

from ai_ticket_agent.genai.ingest import document_loader


def test_empty_folder(tmp_path):
    the_list = document_loader(tmp_path)

    assert the_list == []


def test_no_md_files():
    path = Path("tests/unit")
    the_list = document_loader(path)

    assert the_list == []
