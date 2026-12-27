import sys
from pathlib import Path

from langchain_core.documents import Document

from ai_ticket_agent.core.config import get_settings
from ai_ticket_agent.genai.chunking import chunk_text
from ai_ticket_agent.genai.embedding import build_embedding_model
from ai_ticket_agent.genai.indexing import chunk_indexer


# Charger_documents(dossier: Path)
def document_loader(folder: Path) -> list[Document]:
    if not folder.exists():
        raise FileNotFoundError(f"Dossier FAQ introuvable : {folder}")
    if not folder.is_dir():
        raise NotADirectoryError(f"Le chemin FAQ n'est pas un dossier : {folder}")

    files = sorted(folder.glob("*.md"))
    chunks: list[Document] = []
    for file in files:
        content = file.read_text(encoding="utf-8")
        chunks.extend(chunk_text(content, file.name))
    return chunks


# Main
def main() -> None:

    cfg = get_settings()

    knowledge_folder = cfg.knowledge_folder
    chunks = document_loader(knowledge_folder)
    if not chunks:
        print(
            f"Aucun contenu FAQ à indexer dans {knowledge_folder}. "
            "L'index existant reste inchangé.",
            file=sys.stderr,
        )
        return

    api_key = cfg.llm_api_key
    if api_key is None:
        raise RuntimeError("llm_api_key manquante dans Settings / .env")

    modele = build_embedding_model(api_key)

    ingest = chunk_indexer(chunks, modele)
    print(ingest)


if __name__ == "__main__":
    main()
