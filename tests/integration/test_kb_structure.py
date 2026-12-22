from pathlib import Path

from ai_ticket_agent.genai.chunking import chunk_text


def test_kb_files():
    folder = Path("data/knowledge_base/")
    files = sorted(folder.glob("*.md"))

    for file in files:
        content = file.read_text(encoding="utf-8")
        source_name = file.name

        chunks = chunk_text(content, source_name)

        question_nb = content.count("##")

        assert question_nb == len(chunks)
