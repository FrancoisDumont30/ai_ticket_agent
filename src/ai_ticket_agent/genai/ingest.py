from pathlib import Path

from langchain_core.documents import Document

from ai_ticket_agent.genai.chunking import chunk_text
from ai_ticket_agent.genai.embeding import build_embedding_model
from ai_ticket_agent.genai.indexer import chunk_indexer


# Charger_documents(dossier: Path)
def document_loader(folder: Path) -> list[Document]:
    files = sorted(folder.glob("*.md"))
    chunks: list[Document] = []
    for file in files:
        content = file.read_text(encoding="utf-8")
        chunks.extend(chunk_text(content, file.name))
    return chunks


# Main
def main() -> None:
    folder = Path("data/knowledge_base/")
    chuncks = document_loader(folder)

    modele = build_embedding_model()

    ingest = chunk_indexer(chuncks, modele)
    print(ingest)


if __name__ == "__main__":
    main()

# Charger la configuration.
# Charger les documents de data/knowledge_base.
# Créer le modèle, indexer, afficher le nombre.

# Termine par le bloc if __name__ == "__main__":
