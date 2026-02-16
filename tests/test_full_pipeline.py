from app.services.script_service import ScriptService
from app.services.voice_service import VoiceService
from app.services.video_service import VideoService

script_service = ScriptService(...)
voice_service = VoiceService(...)
video_service = VideoService(...)

script = script_service.generate_script("Aries today")

audio = voice_service.generate_voice_with_music(
    text=script,
    narration_path="outputs/audio/narration.mp3",
    music_path="assets/bg_music.mp3",
    final_audio_path="outputs/audio/final.mp3"
)

video = video_service.generate_video(
    background_video="assets/output_hevc.mp4",
    audio_file=audio,
    output_file="outputs/video/horoscope.mp4"
)

print("Pipeline completed:", video)