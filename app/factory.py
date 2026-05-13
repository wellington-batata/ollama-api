import os
from app.providers.base import ChatProvider
from app.providers.mock import MockProvider
from app.providers.ollama import OllamaProvider

def build_provider() -> ChatProvider:
    provider = os.getenv("CHAT_PROVIDER", "mock").lower()

    print(f"Using chat provider: {provider}")

    if provider == "ollama":
        model = os.getenv("OLLAMA_MODEL", "gemma4:e4b")
        temperature = float(os.getenv("OLLAMA_TEMPERATURE", "0.2"))
        return OllamaProvider(model=model, temperature=temperature)

    return MockProvider()