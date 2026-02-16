from gtts import gTTS
from media_engine.providers.base_tts import BaseTTS
from app.utils.logger import logger

class GTTSProvider(BaseTTS):

    def synthesize(self, text: str, output_path: str = "outputs/audio/narration.mp3") -> str:
        logger.info("Using gTTS provider for synthesis...")
        
        tts = gTTS(text=text, lang="hi")
        tts.save(output_path)

        logger.info(f"Audio saved at {output_path}")
        return output_path