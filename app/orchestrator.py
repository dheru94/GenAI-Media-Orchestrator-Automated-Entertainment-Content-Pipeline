import os
from typing import List, Dict

from app.services.script_service import ScriptService
from app.services.voice_service import VoiceService
from app.services.video_service import VideoService
from app.utils.logger import logger


ZODIAC_SIGNS: List[str] = [
    "Aries",
    "Taurus",
    "Gemini",
    "Cancer",
    "Leo",
    "Virgo",
    "Libra",
    "Scorpio",
    "Sagittarius",
    "Capricorn",
    "Aquarius",
    "Pisces",
]


def ensure_output_dirs() -> None:
    os.makedirs("outputs/audio", exist_ok=True)
    os.makedirs("outputs/video", exist_ok=True)


def run_single_video(
    topic: str,
    content_type: str = "daily_horoscope",
    language: str = "hi",
    tone: str = "emotional and engaging",
    duration_seconds: int = 60,
    background_video: str = "assets/background.mp4",
    background_music: str = "assets/music.mp3",
) -> str:
    """
    High-level API: generate one video from a topic.
    """
    ensure_output_dirs()

    script_service = ScriptService(provider="gemini")
    voice_service = VoiceService(provider="gtts")
    video_service = VideoService()

    logger.info(
        "Generating script",
        extra={
            "stage": "script_generation",
            "topic": topic,
            "content_type": content_type,
            "language": language,
            "tone": tone,
            "target_duration_seconds": duration_seconds,
        },
    )

    script = script_service.generate_script(
        topic=topic,
        content_type=content_type,
        language=language,
        tone=tone,
        duration_seconds=duration_seconds,
    )

    narration_path = "outputs/audio/narration.mp3"
    final_audio_path = "outputs/audio/final_audio.mp3"

    logger.info(
        "Generating voice with music",
        extra={
            "stage": "audio_synthesis",
            "music_path": background_music,
            "narration_path": narration_path,
            "final_audio_path": final_audio_path,
        },
    )

    final_audio = voice_service.generate_voice_with_music(
        text=script,
        music_path=background_music,
        narration_path=narration_path,
        final_audio_path=final_audio_path,
    )

    output_video_path = "outputs/video/final_video.mp4"

    logger.info(
        "Composing video",
        extra={
            "stage": "video_composition",
            "background_video": background_video,
            "audio_file": final_audio,
            "output_path": output_video_path,
        },
    )

    final_video = video_service.create_video(
        bg_video=background_video,
        audio_file=final_audio,
        output_path=output_video_path,
    )

    logger.info("Generated video", extra={"stage": "completed", "output_video": final_video})
    return final_video


def run_batch_horoscope_for_all_signs(
    content_type: str = "daily_horoscope",
    language: str = "hi",
    tone: str = "emotional and engaging",
    duration_seconds: int = 60,
) -> Dict[str, str]:
    """
    Generate horoscope videos for all 12 zodiac signs in one batch.
    Returns a mapping of sign -> output video path.
    """
    ensure_output_dirs()

    results: Dict[str, str] = {}

    for sign in ZODIAC_SIGNS:
        topic = f"{sign} today"
        logger.info("Starting batch item", extra={"stage": "batch_start", "sign": sign, "topic": topic})
        try:
            output_path = f"outputs/video/{sign.lower()}_horoscope.mp4"

            # Reuse the single-run pipeline but override the final path
            script_service = ScriptService(provider="gemini")
            voice_service = VoiceService(provider="gtts")
            video_service = VideoService()

            script = script_service.generate_script(
                topic=topic,
                content_type=content_type,
                language=language,
                tone=tone,
                duration_seconds=duration_seconds,
            )

            narration_path = f"outputs/audio/{sign.lower()}_narration.mp3"
            final_audio_path = f"outputs/audio/{sign.lower()}_final_audio.mp3"

            final_audio = voice_service.generate_voice_with_music(
                text=script,
                music_path="assets/music.mp3",
                narration_path=narration_path,
                final_audio_path=final_audio_path,
            )

            final_video = video_service.create_video(
                bg_video="assets/background.mp4",
                audio_file=final_audio,
                output_path=output_path,
            )

            logger.info(
                "Batch item completed",
                extra={"stage": "batch_completed", "sign": sign, "output_video": final_video},
            )
            results[sign] = final_video
        except Exception as exc:
            logger.exception("Batch item failed", extra={"stage": "batch_failed", "sign": sign, "error": str(exc)})
            results[sign] = ""

    return results


if __name__ == "__main__":
    # Default behaviour: generate a single Aries video.
    run_single_video(topic="Aries today")










# from app.services.voice_service import VoiceService
# from app.services.video_service import VideoService

# def run_pipeline():

#     voice_service = VoiceService(provider="gtts")
#     video_service = VideoService()

#     text = "आज आपका दिन शुभ रहेगा"

#     final_audio = voice_service.generate_voice_with_music(
#         text=text,
#         music_path="assets/music.mp3",
#         narration_path="outputs/audio/narration.mp3",
#         final_audio_path="outputs/audio/final_audio.mp3"
#     )

#     final_video = video_service.create_video(
#         bg_video="assets/background.mp4",
#         audio_file=final_audio,
#         output_path="outputs/video/final_video.mp4"
#     )

#     print("Generated:", final_video)


# if __name__ == "__main__":
#     run_pipeline()










# from app.services.script_service import ScriptService
# from app.services.voice_service import VoiceService
# from app.services.music_service import MusicService
# from app.services.video_service import VideoService
# from app.services.upload_service import UploadService

# class LongformPipeline:

#     def __init__(self):
#         self.script_service = ScriptService()
#         self.voice_service = VoiceService()
#         self.music_service = MusicService()
#         self.video_service = VideoService()
#         self.upload_service = UploadService()

#     def run(self, sign: str, year: str):

#         script = self.script_service.generate(sign, year)
#         audio = self.voice_service.synthesize(script)
#         final_audio = self.music_service.mix(audio)
#         video = self.video_service.render(final_audio)

#         title = f"{sign} राशिफल {year}"
#         description = f"{year} का {sign} का वार्षिक राशिफल देखें।"

#         self.upload_service.publish(video, title, description)









# # class ContentOrchestrator:

# #     def __init__(self, config):
# #         self.script_service = ScriptService()
# #         self.voice_service = VoiceService()
# #         self.video_service = VideoService()
# #         self.upload_service = UploadService()

# #     def run_pipeline(self, content_type, persona, metadata):
# #         script = self.script_service.generate(metadata, persona)
# #         audio = self.voice_service.synthesize(script)
# #         video = self.video_service.render(audio)
# #         self.upload_service.publish(video, metadata)
