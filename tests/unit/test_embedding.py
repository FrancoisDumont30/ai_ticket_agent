import pytest
from pydantic import ValidationError

from ai_ticket_agent.genai.embeding import build_embedding_model


def test_embedding_without_api_key():
    with pytest.raises(ValidationError, match="GoogleGenerativeAIEmbeddings"):
        build_embedding_model(api_key=None)
