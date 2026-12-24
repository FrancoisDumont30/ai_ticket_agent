from google import genai  # ou votre client GenAI

from ai_ticket_agent.core.config import get_settings


def get_genai_client() -> genai.Client:
    if get_settings.google_api_key is None:
        raise RuntimeError("GOOGLE_API_KEY manquante dans l'environnement ou .env")
    return genai.Client(api_key=get_settings.google_api_key.get_secret_value())
