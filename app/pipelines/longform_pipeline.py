from app.services.script_service import ScriptService
from app.services.voice_service import VoiceService
from app.services.music_service import MusicService
from app.services.video_service import VideoService
from app.services.upload_service import UploadService

class LongformPipeline:

    def __init__(self):
        self.script_service = ScriptService()
        self.voice_service = VoiceService()
        self.music_service = MusicService()
        self.video_service = VideoService()
        self.upload_service = UploadService()

    def run(self, sign: str, year: str):

        script = self.script_service.generate(sign, year)
        audio = self.voice_service.synthesize(script)
        final_audio = self.music_service.mix(audio)
        video = self.video_service.render(final_audio)

        title = f"{sign} राशिफल {year}"
        description = f"{year} का {sign} का वार्षिक राशिफल देखें।"

        self.upload_service.publish(video, title, description)