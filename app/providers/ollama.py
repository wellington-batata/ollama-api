from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage
from app.providers.base import ChatProvider

class OllamaProvider(ChatProvider):
    def __init__(self, model: str, temperature: float = 0.2):
        self.llm = ChatOllama(model=model, temperature=temperature)
        self.model = model

    @property
    def name(self) -> str:
        return f"ollama:{self.model}"
    
    @property
    def temperature(self) -> float:
        return self.llm.temperature
    
    @temperature.setter
    def temperature(self, value: float) -> None:
        self.llm.temperature = value

    def chat(self, message: str, system_message: str | None = None) -> str:
        msgs = [
            SystemMessage(content=system_message),
            HumanMessage(content=message),
        ]
        out = self.llm.invoke(msgs)
        return out.content