from abc import ABC, abstractmethod

class ChatProvider(ABC):
    @property
    @abstractmethod
    def name(self) -> str:
        pass

    @abstractmethod
    def chat(self, message: str, system_message: str | None = None) -> str:
        pass