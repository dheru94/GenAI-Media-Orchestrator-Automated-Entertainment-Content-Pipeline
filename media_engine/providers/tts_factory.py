from .tts_gtts import GTTSEngine

class TTSFactory:

    @staticmethod
    def get_provider(name="gtts"):

        if name == "gtts":
            return GTTSEngine()

        raise ValueError(f"Unsupported TTS provider: {name}")
