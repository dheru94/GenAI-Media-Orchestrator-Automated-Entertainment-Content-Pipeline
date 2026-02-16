from gtts import gTTS
from .base_tts import BaseTTS

class GTTSEngine(BaseTTS):

    def __init__(self, language="hi"):
        self.language = language

    def generate_audio(self, text: str, output_path: str) -> str:
        tts = gTTS(text=text, lang=self.language)
        tts.save(output_path)
        return output_path
