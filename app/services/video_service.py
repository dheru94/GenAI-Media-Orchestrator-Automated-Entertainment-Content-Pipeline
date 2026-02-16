from media_engine.video_engine import VideoEngine

class VideoService:

    def __init__(self):
        self.engine = VideoEngine()

    def create_video(
        self,
        bg_video: str,
        audio_file: str,
        output_path: str
    ) -> str:

        return self.engine.compose_video(
            background_video=bg_video,
            audio_file=audio_file,
            output_file=output_path
        )
