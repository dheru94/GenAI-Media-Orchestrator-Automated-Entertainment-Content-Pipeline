from video_maker import add_background_music
from app.utils.logger import logger

class MusicService:

    def mix(self, audio_file: str):
        logger.info("Adding background music...")
        return add_background_music(audio_file)