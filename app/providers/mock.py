from app.providers.base import ChatProvider

class MockProvider(ChatProvider):
    @property
    def name(self) -> str:
        return "mock"

    def chat(self, message: str, user_id: str | None = None) -> str:
        # Simula resposta para testes de frontend/backend sem custo
        return f"Resposta simulada para: {message}"