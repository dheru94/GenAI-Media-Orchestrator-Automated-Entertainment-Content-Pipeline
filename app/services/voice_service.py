from media_engine.providers.tts_factory import TTSFactory
from media_engine.audio_engine import AudioEngine

class VoiceService:

    def __init__(self, provider="gtts"):
        self.tts = TTSFactory.get_provider(provider)
        self.audio_engine = AudioEngine()

    def generate_voice_with_music(
        self,
        text: str,
        music_path: str,
        narration_path: str,
        final_audio_path: str
    ) -> str:

        narration = self.tts.generate_audio(text, narration_path)

        final_audio = self.audio_engine.add_background_music(
            narration_file=narration,
            music_file=music_path,
            output_file=final_audio_path
        )

        return final_audio