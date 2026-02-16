from app.services.voice_service import VoiceService

voice_service = VoiceService(provider="gtts")

audio = voice_service.generate_voice_with_music(
    text="आज आपका दिन बहुत शुभ रहेगा।",
    music_path="assets/bg_music.mp3",
    narration_path="outputs/audio/narration.mp3",
    final_audio_path="outputs/audio/final_audio.mp3"
)

print("Audio generated:", audio)
