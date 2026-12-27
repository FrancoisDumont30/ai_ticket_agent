from google import genai

from ai_ticket_agent.core.config import get_settings


def get_genai_client() -> genai.Client:
    api_key = get_settings().llm_api_key
    if api_key is None:
        raise RuntimeError("LLM_API_KEY manquante dans l'environnement ou .env")
    return genai.Client(api_key=api_key.get_secret_value())
