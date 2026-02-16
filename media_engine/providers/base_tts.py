from abc import ABC, abstractmethod

class BaseTTS(ABC):

    @abstractmethod
    def generate_audio(self, text: str, output_path: str) -> str:
        pass
