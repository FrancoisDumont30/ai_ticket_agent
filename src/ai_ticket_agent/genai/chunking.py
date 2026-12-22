from pathlib import Path

from langchain_core.documents import Document
from langchain_text_splitters import MarkdownHeaderTextSplitter

from ai_ticket_agent.monitoring.logger import logger


def chunk_text(content: str, source: str) -> list[Document]:

    file = Path(source).name

    splitter = MarkdownHeaderTextSplitter(
        headers_to_split_on=[("#", "doc_title"), ("##", "question")],
        strip_headers=False,
    )

    docs = splitter.split_text(content)

    for d in docs:
        d.metadata["source"] = file

        # log warning if no answer
        question = d.metadata.get("question")

        if question:
            question_lenght = len(question)
            content_lenght = len(d.page_content)

            if content_lenght < question_lenght + 4:
                logger.warning(
                    f"The document {source} is not well formated, see question {question}"
                )

        else:
            logger.warning(f"A question is missing in document {source}")

    return docs
